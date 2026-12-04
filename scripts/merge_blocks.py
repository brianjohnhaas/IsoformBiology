#!/usr/bin/env python3
"""Merge per-agent claim blocks into a research file, without reflowing it.

Parallel research and corrections passes cannot all edit one research file, so
each agent writes only its own records to its own YAML file and this merges
them. The merge has to be invisible in the diff apart from the records that
actually changed, or a reviewer cannot see what a pass did.

Every research file in this project was dumped by PyYAML, but at a width that
differs per file: 100, 105 and 110 are all in use. Dumping at the wrong width
reflows every long scalar and buries the real change in ten thousand lines of
noise. So the width is detected by round-tripping the base file and taking the
candidate that reproduces it most closely, and the detection is reported.

Usage:
    python3 scripts/merge_blocks.py research/07-neuro-mendelian.yml block*/claims.yml
    python3 scripts/merge_blocks.py <base> <blocks...> --dry-run
    python3 scripts/merge_blocks.py <base> <blocks...> --width 105
"""
from __future__ import annotations

import collections
import difflib
import pathlib
import re
import sys

import yaml

WIDTHS = (100, 105, 110, 95, 90, 120, 80)
NUM = re.compile(r"\d[\d,.]*\d|\d")


def dump(data: dict, width: int) -> str:
    return yaml.dump(data, width=width, default_flow_style=False,
                     allow_unicode=True, sort_keys=False)


def detect_width(path: pathlib.Path, data: dict) -> tuple[int, int]:
    """Pick the dump width that reproduces this file most closely.

    Cost is the real diff size, not a positional line comparison: one inserted
    line shifts every line after it and makes a near-perfect width look as bad
    as a wrong one.
    """
    original = path.read_text().splitlines()
    best, best_cost = WIDTHS[0], None
    for w in WIDTHS:
        cost = sum(1 for line in difflib.unified_diff(
            original, dump(data, w).splitlines(), n=0, lineterm="")
            if line and line[0] in "+-" and not line.startswith(("---", "+++")))
        if best_cost is None or cost < best_cost:
            best, best_cost = w, cost
        if cost == 0:
            break
    return best, best_cost


def nums(text: str) -> collections.Counter:
    return collections.Counter(n.rstrip(".,") for n in NUM.findall(str(text)))


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    width_arg = None
    if "--width" in sys.argv:
        width_arg = int(sys.argv[sys.argv.index("--width") + 1])
        args = [a for a in args if a != str(width_arg)]
    base_path, block_paths = pathlib.Path(args[0]), [pathlib.Path(a) for a in args[1:]]
    if not block_paths:
        sys.exit("no block files given")

    base = yaml.safe_load(base_path.read_text())
    width, cost = (width_arg, None) if width_arg else detect_width(base_path, base)
    print(f"{base_path.name}: dump width {width}"
          + (f", round-trip differs on {cost} line(s)" if cost is not None else ""))
    if cost:
        print("  (a non-zero round-trip means the file was hand-edited since it was "
              "dumped; those lines reflow in this merge)")

    by_id = {c["id"]: i for i, c in enumerate(base["claims"])}
    added, replaced, problems = [], [], 0

    for bp in block_paths:
        block = yaml.safe_load(bp.read_text()) or {}
        if not isinstance(block, dict) or not (block.get("claims") or block.get("leads")):
            print(f"  SKIPPED {bp}: no claims and no leads")
            continue
        for c in block.get("claims") or []:
            cid = c["id"]
            if cid in by_id:
                old = base["claims"][by_id[cid]]
                changed = sorted({k for k in set(old) | set(c)
                                  if old.get(k) != c.get(k)})
                lost = nums(old.get("claim", "")) - nums(c.get("claim", ""))
                gained = nums(c.get("claim", "")) - nums(old.get("claim", ""))
                base["claims"][by_id[cid]] = c
                replaced.append((cid, bp.parent.name, changed, lost, gained))
            else:
                base["claims"].append(c)
                added.append((cid, bp.parent.name, c["source"].get("bibkey")))
        for lead in block.get("leads") or []:
            base.setdefault("leads", []).append(lead)
            print(f"  lead appended from {bp.parent.name}")

    seen = collections.Counter(c["id"] for c in base["claims"])
    for cid, n in seen.items():
        if n > 1:
            print(f"DUPLICATE id after merge: {cid} x{n}")
            problems += 1

    # SCHEMA.md forbids two records sharing a (doc_id, lines) anchor unless the
    # whole document is one line, because it usually means one piece of
    # evidence counted twice. Nothing checked this, and a corrections pass
    # found two collisions that each sat in a different agent's block, so
    # neither agent could see them. Reported as a warning, not a failure: the
    # single-line-abstract case is legitimate and common.
    anchors = collections.defaultdict(list)
    for c in base["claims"]:
        ev = c.get("evidence") or {}
        key = (c.get("source", {}).get("doc_id"), str(ev.get("lines")))
        if all(key):
            anchors[key].append(c["id"])
    for (doc, lines), ids in sorted(anchors.items()):
        if len(ids) > 1:
            print(f"note: shared anchor {doc} {lines}: {', '.join(sorted(ids))}"
                  f" (legitimate only if the document is a single line and the"
                  f" quotes differ)")

    for cid, who, changed, lost, gained in sorted(replaced):
        print(f"  replaced {cid} ({who}) fields={','.join(changed) or 'none'}")
        if lost or gained:
            print(f"      numbers in claim: lost {sorted(lost.elements())} "
                  f"gained {sorted(gained.elements())}")
    for cid, who, bib in sorted(added):
        print(f"  added    {cid} ({who}) @{bib}")

    print(f"\n{len(added)} added, {len(replaced)} replaced, "
          f"{len(base['claims'])} claims total, {problems} problem(s)")
    if problems:
        return 1
    if dry:
        print("(dry run, nothing written)")
        return 0
    base_path.write_text(dump(base, width))
    print(f"wrote {base_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
