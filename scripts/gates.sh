#!/usr/bin/env bash
# Run every CI gate, in CI's order, and exit non-zero if any of them fails.
#
# This exists because of a specific mistake. Running the gates in an ad-hoc
# shell loop that prints PASS and FAIL still exits zero, so a `&& git commit`
# after it commits whatever the gates just said. That shipped two faults in one
# commit on 2026-12-12, both of them in sentences the same commit had written.
#
# Usage:  bash scripts/gates.sh        # all of them, stop reporting at the end
#         bash scripts/gates.sh -q     # only the failures
set -u
cd "$(dirname "$0")/.."

QUIET=0
[ "${1:-}" = "-q" ] && QUIET=1

run() {
  local name="$1"; shift
  local out
  if out=$("$@" 2>&1); then
    [ "$QUIET" -eq 1 ] || printf '%-22s PASS\n' "$name"
    return 0
  fi
  printf '%-22s FAIL\n' "$name"
  printf '%s\n' "$out" | sed 's/^/    /'
  return 1
}

fails=0
run check_overlap     python3 -I scripts/check_overlap.py      || fails=$((fails+1))
run check_claim_echo  python3 -I scripts/check_claim_echo.py   || fails=$((fails+1))
run build_bib         python3 -I scripts/build_bib.py --check  || fails=$((fails+1))
run check_citations   python3 -I scripts/check_citations.py    || fails=$((fails+1))
run check_own_counts  python3 -I scripts/check_own_counts.py   || fails=$((fails+1))
run check_figures     python3 -I scripts/check_figures.py      || fails=$((fails+1))
run check_fig_text    python3 -I scripts/check_fig_text.py     || fails=$((fails+1))
run check_withdrawn   python3 -I scripts/check_withdrawn.py    || fails=$((fails+1))
run check_headings    python3 -I scripts/check_headings.py     || fails=$((fails+1))
run check_xrefs       python3 -I scripts/check_xrefs.py        || fails=$((fails+1))
run check_style       python3 -I scripts/check_style.py        || fails=$((fails+1))
run check_accounting  python3 -I scripts/check_accounting.py   || fails=$((fails+1))
run check_twins       python3 -I scripts/check_twin_records.py || fails=$((fails+1))

echo
if [ "$fails" -eq 0 ]; then
  echo "all 13 gates pass"
else
  echo "$fails gate(s) FAILED - do not commit"
fi
exit "$fails"
