#!/usr/bin/env bash
# Rebuild every derived Run 2 register and report in dependency order (local only; no network, no Drive writes).
#   RUN2_REG_VERSION=run2-v2.0 bash scripts/rebuild_all.sh [--with-near-duplicates]
# Order: correction decisions -> consolidation -> (near-duplicates) -> crosswalk text corroboration + field text support ->
#        consolidation again (picks up corroboration) -> coverage matrix -> reports -> validation -> tests.
set -euo pipefail
cd "$(dirname "$0")/.."
: "${RUN2_REG_VERSION:=run2-v2.0-dev}"
export RUN2_REG_VERSION
py() { python3 -I "$@"; }
py scripts/decide_corrections.py
py scripts/consolidate_r2.py
if [[ "${1:-}" == "--with-near-duplicates" ]]; then
  py scripts/near_duplicates.py > logs/near_duplicates_stdout.txt
  tail -c 600 logs/near_duplicates_stdout.txt; echo
fi
py scripts/corroborate_crosswalk.py
py scripts/field_text_support.py
py scripts/consolidate_r2.py
py scripts/build_coverage.py
py scripts/build_reports.py
py scripts/validate_r2.py | tail -14
python3 -m pytest -q tests | tail -1
