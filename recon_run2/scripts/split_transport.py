#!/usr/bin/env python3
"""Lossless byte-split transport for originals larger than the Drive connector per-call cap.

The Google Drive connector refuses any call over 10 MB (about 7.5 MB of file once base64-encoded),
so an original that is larger is stored as consecutive raw byte ranges ("parts") plus a JSON
manifest. Nothing is compressed, re-rendered or modified: concatenating the parts in order gives
back the original bytes exactly, which `reassemble` verifies with SHA-256.

  split       python3 split_transport.py split <original> <out_dir> [--part-bytes 7000000]
              writes <out_dir>/<name>.partNNNofMMM and <out_dir>/<name>.transport_manifest.json
  reassemble  python3 split_transport.py reassemble <manifest.json> <parts_dir> <output_file>
              concatenates parts in order, checks every part hash and the whole-file SHA-256;
              exits 1 (and deletes the partial output) on any mismatch
  verify      python3 split_transport.py verify <manifest.json> <parts_dir>
              checks part hashes and whole-file hash without writing output

The manifest records: original filename, doc_id, whole-file SHA-256 and size, part size, and for
each part its index, filename, byte offset, length and SHA-256. Drive file IDs of uploaded parts
are recorded separately in the persistence manifest (registers/persistence_manifest.json).
"""
import argparse
import hashlib
import json
import os
import sys

DEFAULT_PART = 7_000_000  # bytes; 7.0 MB raw -> ~9.33 MB base64, under the 10 MB call cap


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def split(src, out_dir, part_bytes=DEFAULT_PART, doc_id=None):
    os.makedirs(out_dir, exist_ok=True)
    name = os.path.basename(src)
    size = os.path.getsize(src)
    n = max(1, -(-size // part_bytes))
    parts = []
    with open(src, "rb") as f:
        for i in range(n):
            data = f.read(part_bytes)
            pname = f"{name}.part{i + 1:03d}of{n:03d}"
            with open(os.path.join(out_dir, pname), "wb") as g:
                g.write(data)
            parts.append({"index": i + 1, "filename": pname, "offset": i * part_bytes,
                          "length": len(data), "sha256": sha256_bytes(data)})
    man = {
        "schema": "run2.byte_split_transport.v1",
        "doc_id": doc_id or (name.split("__", 1)[0] if name.startswith("DOC-") else None),
        "original_filename": name,
        "original_sha256": sha256_file(src),
        "original_size_bytes": size,
        "part_bytes": part_bytes,
        "part_count": n,
        "parts": parts,
        "reassembly": ("python3 split_transport.py reassemble <this manifest> <dir with parts> <output>; "
                       "equivalently: cat parts in index order > output, then sha256sum output must equal "
                       "original_sha256"),
        "lossless": True,
        "compression": "none",
    }
    mpath = os.path.join(out_dir, f"{name}.transport_manifest.json")
    with open(mpath, "w") as f:
        json.dump(man, f, indent=1)
    return mpath, man


def _check(man, parts_dir, out=None):
    h = hashlib.sha256()
    total = 0
    problems = []
    for p in sorted(man["parts"], key=lambda x: x["index"]):
        pp = os.path.join(parts_dir, p["filename"])
        if not os.path.exists(pp):
            problems.append(f"missing part {p['filename']}")
            continue
        data = open(pp, "rb").read()
        if sha256_bytes(data) != p["sha256"] or len(data) != p["length"]:
            problems.append(f"part hash/length mismatch {p['filename']}")
        h.update(data)
        total += len(data)
        if out:
            out.write(data)
    whole = h.hexdigest()
    if whole != man["original_sha256"]:
        problems.append(f"whole-file sha256 mismatch: got {whole}")
    if total != man["original_size_bytes"]:
        problems.append(f"size mismatch: got {total}")
    return whole, total, problems


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    a1 = sp.add_parser("split"); a1.add_argument("src"); a1.add_argument("out_dir")
    a1.add_argument("--part-bytes", type=int, default=DEFAULT_PART); a1.add_argument("--doc-id")
    a2 = sp.add_parser("reassemble"); a2.add_argument("manifest"); a2.add_argument("parts_dir"); a2.add_argument("output")
    a3 = sp.add_parser("verify"); a3.add_argument("manifest"); a3.add_argument("parts_dir")
    a = ap.parse_args()
    if a.cmd == "split":
        mpath, man = split(a.src, a.out_dir, a.part_bytes, a.doc_id)
        print(json.dumps({"manifest": mpath, "parts": man["part_count"], "sha256": man["original_sha256"]}))
        return 0
    man = json.load(open(a.manifest))
    if a.cmd == "verify":
        whole, total, problems = _check(man, a.parts_dir)
        print(json.dumps({"ok": not problems, "sha256": whole, "bytes": total, "problems": problems}))
        return 0 if not problems else 1
    with open(a.output, "wb") as out:
        whole, total, problems = _check(man, a.parts_dir, out)
    if problems:
        os.remove(a.output)
    print(json.dumps({"ok": not problems, "sha256": whole, "bytes": total, "problems": problems}))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
