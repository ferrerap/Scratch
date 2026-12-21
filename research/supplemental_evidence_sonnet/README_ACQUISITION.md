# supplemental_evidence_sonnet — acquisition summary (2026-12-21)

Scope: evidence acquisition and mechanical source/identity/version checks only. No dossier was edited, no synthesis was done, nothing of the user's earlier research was consulted. Public sources only; no paid APIs; bot walls and 403s were logged, not evaded; no shadow libraries.

Index
- `MASTER_MANIFEST.csv` — all 101 rows (themes A–D) linking each source to its dossier/claim, version, claim-check verdict, quote/number, URL, local path, licence note. Full columns (page, quote, sha256, bytes) are in `<theme>/manifest_<theme>.csv`.
- `<theme>/attempts_<theme>.csv` — every failed or partial attempt with HTTP status.
- `<theme>/files/` (Drive: each theme folder) — the retrieved documents. Theme D small metadata files are bundled in `D_version_metadata_bundle.zip`.
- Themes: A = dossiers 01–04 · B = 05–08 · C = 09–12 · D = 13, 14, Q1, Q2.

Counts (manifest rows): RETRIEVED 52 · PARTIAL 10 · FAILED 8 · UNAVAILABLE 30 · N/A_DUPLICATE 1. Claim-check verdicts: SUPPORTS_AS_STATED 41 · DIFFERS 6 · NOT_FOUND_IN_THIS_VERSION 13 (several of these = no file obtained) · N/A 41.
"Retrieved" means a file was kept and its identity (title/authors/series/version) checked; it does not mean the dossier claim was re-evaluated.

## Mechanical findings that touch dossier claims (for Fable to act on; nothing was changed)
Version/number mismatches between a dossier citation and the document actually opened:
1. 02 Colmer et al. EU ETS: Nov 2020 CRC TR 224 WP = 8–12% (Phase II only); CEP DP 1728 (rev. Mar 2023) = 14–16% (14% Ph I, 16.3% Ph II). Both retained (A08/A09). REStud published text not obtained.
2. 02 Bistline-Mehrotra-Wolfram: BPEA conference draft gives $63/$83/$124 per tonne; the dossier's "$36–87" is not in it (A10). Possibly another version or a misquote.
3. 03 De Loecker-Eeckhout-Unger: author manuscript (Nov 2019) shows 21%→61%; Traina's 2018 critique cites an earlier 18%→67% — figures changed across versions.
4. 05 Davis et al. PE: the 8% productivity and −1.7% earnings figures are in the 2019 draft (Jena 2021-013), not in Hoover WP 21112 (Jul 2021), which has +7.5pp productivity and ±13% employment (B02).
5. 08 OECD Side-by-Side: primary text (88 pp, 5 Jan 2026) never names the US; elective safe harbour for groups whose parent jurisdiction is on a Central Record list; the US-specific statement depends on a separate listing not retrieved (B13).
6. 08 Kleven EITC: only the Oct 2019 NBER draft was obtained; "~500 event studies" absent; published version is J. Public Economics 2024, not JPE (B14).
7. 07 Norway: the NOK 542bn / 2.7% draw is not in the NBIM annual report 2025 (it is a Finance Ministry budget figure); NBIM page confirms 22,014bn / 14,932bn / 5,589bn at end-Q3 2026 (B08). H1-2026 report shows 22,683bn (> Q3 figure; unexplained).
8. 07 Hsieh: what was retrieved is a 2-page referee report (Oct 2023) on an earlier Greaney draft, not a reply to the April 2026 published comment; Greaney full text not retrievable (AEA landing page only).
9. 09 Olken: −8pp confirmed; control baseline ≈28pp in the 2005 WP vs dossier's ~24% (C05).
10. 12 Gonçalves: LSE thesis 1–4 per 1,000 (5–20%); published World Development paper (checked on a copy not kept) 1–2 per 1,000 (5–10%); Touchton-Wampler 11% (C10).
11. 11 Eliason EPO −49.4%: not found; the cited author page now hosts a different, retitled AER draft dated 2026-06-22 (C02).
12. 12 Gitcoin R11 0.61% fraud tax not on the retrieved page; 6.4% and 83% match.
13. 10 IMF GFSR Apr 2014 ch.3: now retrieved; ratings-based subsidy ranges US $15–70bn, Japan $25–110bn, UK $20–110bn, euro area $90–300bn — confirms the lower bounds that were [M] (C01).
14. 04 Célérier-Vallée: sample is French Grandes Écoles graduates (dossier says "engineering graduates"); 01 Santoleri et al.: Phase II grants show sizeable effects (EU SME Instrument — different programme from Howell's SBIR).
15. 13/14: JLR retrieved is the Aug 2023 WP (not the Annual Review version); Braghieri-Levy-Makarin is the 2021 WP (0.085 SD), not AER 2022; Singapore now has 2025 data (91.2% owner-occupied); Holtmann −28% robot installations confirmed in the paper itself; Hartung-Jung-Kuhn 76% confirmed.
16. 02 EPA 2023 SC-GHG: official report reproduces $120/$190/$340 (Table ES.1, PDF p10) — local only (too large for Drive upload).
17. 01 Gavi PCV AMC full report (Oct 2021): says no R&D acceleration (p6); supply shortages first 3–4 years (p50). 03 Federal Register 12 Feb 2026 confirms FTC 3–1 vote of 5 Sep 2025 to dismiss appeals / remove the non-compete rule.

## Reproducibility inputs (Q1, Q2) — records only, nothing re-analysed
- Q2: Dataverse T5AKAW has only v1.0 (2019-11-21); `website_data.zip` is byte-identical to the file already used (md5 c191233b…), 120 rows = 108 policies + 12 group averages. The paper's "133 policy changes" vs 108 is NOT explained by any dataset version. mvpf-climate HEAD 211005c6 (2025-09-04; 100 policy rows); welfare_analysis HEAD 078ffc70 (2020-07-01). The original session never recorded its clone hashes, so a match is unconfirmed. Unjournal evaluation summary (Zenodo, CC-BY) retrieved. Hahn et al. AER 116(7) landing page saved; replication package doi:10.3886/E239169V1 (not downloaded). 451-policy Policy Impacts Library: no static CSV/bulk release found.
- Q1: WID bulk files dated 2026-12-18; all 2,624 US rows in the saved extract match the current file (only US compared). OECD dataflow versions CBC/TUD/EPL 1.0, PMR 1.4 (PMR covers 2018–2023 only; 1998–2013 not available). OWID PWT chart = PWT 11.0. Auten-Splinter JPE 2024 replication package (Dataverse NZ8YIT v1.1, CC0): README, SAS code, ~90-tab output spreadsheet retrieved, md5s match API; 1979+ code needs confidential IRS data.

## Local-only files (over the Drive connector's ~7.5 MB per-call limit; not uploaded; exact URLs in manifests)
- A: `02_epa2023_scghg_report_ria_supplement.pdf` (9.2 MB)
- B: `05_jager2020_labor_boardroom_iab-dp0820.pdf` (10.3 MB); `07_nbim2026_gpfg_half_year_2026.pdf` (10.0 MB)
- C: `09_iwc2025_independent-water-commission-final-report_2025-07-21.pdf` (14.7 MB)
Local path: /home/user/Scratch/research/supplemental_evidence_sonnet/<theme>/files/ (container is ephemeral; re-fetch from manifest URL if needed).

## Remaining important gaps (not obtainable legitimately here)
Bot-walled or paywalled: Howell 2017 (Phase II null), Nordhaus 2004 "2.2%", CBO "13 of 1,300" letter, Costello et al. 2008, Cook et al. NYC 22% PM2.5 provenance, Blouin-Robinson, Lockwood-Nathanson-Weyl JPE table, Basu/Raval critiques, Outterson 2021, REStud Colmer, Gilens-Page / Branham et al. / Bashir (the ~90%/53% figures remain secondary), Admati et al., Umlauf/Campbell-Froot/Bazot (Swedish FTT), Cellini-Turner, Kannan et al., Eliason QJE 2020, SEED OK 2021 report (open access but blocked), Sarkisyan Pix, EPI BP406 59.7%/15.8%, CBO household income, BLS union release, FCC auctions, Pew Minneapolis, ACT Treasury, Murray & Helm, Oates & Schwab, Cengiz et al., Clemens et al. w34033, Gupta et al. PE nursing homes (connection resets / TLS mismatch), carried-interest CBO figure, ARV 2017, Costinot-Werning, Dell'Acqua et al. (~40%), Singapore MOF FY2024 (S$24.0bn), Hahn et al. full text.
Not attempted (dossier already had full text or lower priority): Philippon-Reshef, Aquilina et al., Cremers/Almeida tables, Kennedy/CRZZ/Jakobsen re-checks, Commonwealth Grants Commission.
Retrieved-then-deleted for licence reasons (link only): Cunningham et al. (5.3–7.4% verified p7), Arqué-Castells & Spulber, Stiglitz 2015 JPubE, Touchton-Wampler, Gonçalves published version. Fort et al. 2026 returned a 3 KB stub.
One attempt (Wayback copy of a 403'd NBER PDF) was declined by the permission classifier and not retried.
