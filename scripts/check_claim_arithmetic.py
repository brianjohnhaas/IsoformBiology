#!/usr/bin/env python3
"""Does a claim's own arithmetic close?

Every other check here compares a claim against something outside it: the lines
it cites, the quote beside it, the prose that uses it. None asks whether the
numbers *inside one claim* are consistent with each other. A fable-model read of
chapter 10 found two that are not, by doing the division in its head:

  - `VAR-371` gives 60 associations and says 64.5 per cent of them were
    associated with more than one isoform. 64.5 per cent of 60 is 38.7.
  - `VAR-427` gives 517 cases split between two panels, then 7 of 292 on one
    and 5 of 237 on the other. 292 and 237 make 529.

Neither is necessarily a transcription error: a source can round, a total can
be stated over a different set than the parts. But a number that does not close
is a question the record should answer in its note, and both of those are
silent. Three shapes are checked, all of them narrow on purpose, because a check
that guesses at which numbers in a sentence belong together is a check nobody
will keep running:

1. **A share printed beside its parts**, as "2.4 per cent (7 of 292)" or
   "155 of its splicing QTLs, 11 per cent". The division has to come out, within
   half a unit of the last printed decimal place.
2. **A share of a count named in the same claim**, as "60 associations ... 64.5
   per cent of them". The test is not that the product is a whole number, which
   would fire on every rounded percentage of a large count. It is whether **any**
   whole number of things could have produced the printed percentage at the
   precision it is printed to. 60 per cent of 12,767 is fine, because 7,660 of
   them rounds to 60.0. 64.5 per cent of 60 is not, because 39 gives 65.0 and 38
   gives 63.3, and nothing gives 64.5.
3. **Parts summed against a stated total**, as "517 cases split between" two
   panels of 292 and 237.

This is a reporting tool and not a gate. It exits 0, because every finding it
has is a pre-existing record defect and a check that blocks a commit on work
somebody did last month gets switched off rather than fixed. Run it after a
records pass and triage what it prints.

Usage: python3 scripts/check_claim_arithmetic.py [research/*.yml ...]
"""
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

SHARE_PARTS = [
    re.compile(r"(\d+(?:\.\d+)?)\s*per cent\s*\(\s*([\d,]+)\s+of\s+([\d,]+)\s*\)"),
    # No digits may intervene between the pair and the percentage, or the
    # percentage belongs to some other pair in the same sentence.
    re.compile(r"([\d,]+)\s+of\s+(?:its\s+|the\s+)?([\d,]+)[^.,;\d]{0,40}?,\s*"
               r"(\d+(?:\.\d+)?)\s*per cent"),
    re.compile(r"(\d+(?:\.\d+)?)\s*per cent\s*,\s*([\d,]+)\s+of\s+([\d,]+)\s*[,.]"),
]
# "60 <things> ... 64.5 per cent of them"
# The count must be a count. Two shapes used to reach this group and were not
# counts at all: the integer part of a decimal, where "25.7 per cent of them"
# read as 25 against 7, and the low end of a range, where "81.3 to 81.6 per
# cent of them" read as 81 against 81.6. Four of the six findings this script
# reported on 2026-12-19 were one of those two, which is to say the script was
# reporting its own parse rather than anything inside a claim. A lookahead
# refuses both, and a third refuses a scaled figure: "28.2 per cent of 100
# million uniquely mapping reads" read 100 as the denominator of 28.2, where
# the 100 million is a read budget and the real denominator is 3,322 genes.
SHARE_OF_THEM = re.compile(
    r"\b([\d,]{2,})\b(?!\.\d)(?!\s*(?:to|-|\u2013|\u2014)\s*\d)"
    r"(?!\s*(?:million|billion|thousand|M\b|k\b))"
    r"(?:(?!\bper cent\b).){0,400}?"
    r"(\d+(?:\.\d+)?)\s*per cent of them", re.S)
# "517 cases split between" ... "of 292" ... "of 237"
TOTAL_SPLIT = re.compile(
    r"\b([\d,]{3,})\s+\w+(?:\s+\w+)?\s+split between\b(.{0,320})", re.S)
OF_N = re.compile(r"\bof\s+([\d,]{2,})\b")


def num(s: str) -> float:
    return float(s.replace(",", ""))


def places(text: str) -> int:
    m = re.search(r"\.(\d+)", text)
    return len(m.group(1)) if m else 0


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    paths = [pathlib.Path(a) for a in args] or sorted(
        (ROOT / "research").glob("*.yml"))

    checked = 0
    fails: list[str] = []
    for path in paths:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for rec in doc.get("claims") or []:
            text = rec.get("claim") or ""
            rid = rec.get("id", "?")

            for i, pat in enumerate(SHARE_PARTS):
                for m in pat.finditer(text):
                    if i == 1:
                        a, b, pc = num(m[1]), num(m[2]), num(m[3])
                    else:
                        pc, a, b = num(m[1]), num(m[2]), num(m[3])
                    if b == 0 or a > b:
                        continue
                    checked += 1
                    got = a / b * 100
                    tol = max(0.5 / (10 ** places(m[0])), 0.05) + 0.001
                    if abs(got - pc) > tol:
                        fails.append(
                            f"{path.name} {rid}: {m[0].strip()!r}\n"
                            f"      {a:.0f} of {b:.0f} is {got:.3f} per cent, "
                            f"not {pc}")

            for m in SHARE_OF_THEM.finditer(text):
                n, pc = num(m[1]), num(m[2])
                if n < 10 or n > 100000:
                    continue
                checked += 1
                dp = places(m[2])
                lo, hi = int(n * pc / 100) - 1, int(n * pc / 100) + 2
                feasible = [k for k in range(max(lo, 0), hi + 1)
                            if k <= n and round(k / n * 100, dp) == pc]
                if not feasible:
                    near = min((abs(k / n * 100 - pc), k)
                               for k in range(max(lo, 0), hi + 1) if k <= n)[1]
                    fails.append(
                        f"{path.name} {rid}: {pc} per cent of {n:.0f} is a "
                        f"share no whole number gives; {near} of {n:.0f} "
                        f"is {near / n * 100:.{max(dp, 1)}f}")

            for m in TOTAL_SPLIT.finditer(text):
                total = num(m[1])
                parts = [num(x) for x in OF_N.findall(m[2])]
                if len(parts) < 2:
                    continue
                checked += 1
                if abs(sum(parts) - total) > 0.5:
                    fails.append(
                        f"{path.name} {rid}: a total of {total:.0f} split into "
                        f"{' and '.join(f'{p:.0f}' for p in parts)}, "
                        f"which make {sum(parts):.0f}")

    for f in fails:
        print(f"  - {f}")
    print(f"\n{checked} arithmetic relation(s) inside claims checked, "
          f"{len(fails)} that do not close.")
    if fails:
        print("A source may round, and a total may be stated over a different "
              "set than its parts.\nEither is fine, and the record's note "
              "should say which.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
