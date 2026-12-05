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
import subprocess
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

    # A block already applied is a loaded gun. Chapter 9 accumulated eleven
    # block files over two days, and later passes corrected records that earlier
    # blocks also carry, so re-merging an old block silently reverts the newer
    # work. Two such files were identified by hand on 2026-12-05; nothing
    # stopped either from being merged again. A successful merge now leaves a
    # marker beside each block, and a marked block is refused.
    stale = [bp for bp in block_paths
             if bp.with_suffix(bp.suffix + ".merged").exists()]
    if stale and "--force" not in sys.argv:
        print("REFUSING: these blocks were already merged, and re-merging one "
              "reverts whatever a later pass changed in the same records:")
        for bp in stale:
            print(f"    {bp}")
        print("  Pass --force only if you mean to reapply them.")
        return 1

    # Two blocks writing the same field of the same record is order-dependent,
    # and a patch replaces a field wholesale, so the earlier write vanishes with
    # nothing printed. On chapter 11 that was thirty records: six corrections
    # passes ran in parallel and a seventh, the cross-block matrix, patched a
    # note on thirty records that a block pass had also rewritten. The agent
    # that noticed found two of the thirty and said merge order mattered; it
    # mattered thirty times.
    #
    # It is only safe when the later value SUBSUMES the earlier one (the later
    # pass read the earlier block and built on it) or the later entry is a whole
    # record, which is an explicit supersession. Anything else loses work
    # silently, so it stops the merge.
    written: dict[tuple[str, str], tuple[str, object, bool]] = {}
    for bp in block_paths:
        peek = yaml.safe_load(bp.read_text()) or {}
        for c in (peek.get("claims") or []):
            cid = c.get("id")
            whole = bool(c.get("source") or c.get("evidence"))
            for field, val in c.items():
                if field == "id":
                    continue
                key = (cid, field)
                if key in written:
                    who, prev, _ = written[key]
                    subsumes = (isinstance(prev, str) and isinstance(val, str)
                                and " ".join(prev.split()) in " ".join(val.split()))
                    # A whole record is NOT a licence to drop another block's
                    # work. The first version of this guard allowed it as an
                    # "explicit supersession", and a corrections agent found the
                    # case that breaks: one block had added the only tier a
                    # record has ever had, inside its note, and the other sent a
                    # whole record whose note does not contain it. Either order
                    # loses one side, so the test is per field and subsumption
                    # is the only safe answer.
                    if not subsumes:
                        print(f"\nREFUSING: {cid}.{field} is written by {who} and "
                              f"again by {bp.name}, and the second neither contains\n"
                              f"  the first nor replaces the whole record. The first "
                              f"write would be lost with nothing printed.\n"
                              f"  Merge them by hand, or reorder so the pass that "
                              f"built on the other runs last.")
                        return 1
                written[key] = (bp.name, val, whole)

    for bp in block_paths:
        block = yaml.safe_load(bp.read_text()) or {}
        if not isinstance(block, dict) or not (block.get("claims") or block.get("leads")):
            print(f"  SKIPPED {bp}: no claims and no leads")
            continue
        for c in block.get("claims") or []:
            cid = c["id"]
            # A block record carrying no source and no evidence is a PATCH, not
            # a replacement: a corrections or promotion pass that only changes a
            # note writes just the keys it changed. Replacing wholesale would
            # delete that record's source, evidence, claim and quote, which is
            # exactly what this script was about to do to six records on the
            # chapter 8 promotion pass. So patch the named keys and leave the
            # rest, and say which it was in the report.
            # A patch is the SAFE form for a note-only amendment and should be
            # the default for one: it cannot overwrite a field it does not
            # carry. verify_claims.py now recognises one and skips it rather
            # than reporting a missing quote, which it used to, and that false
            # failure is why a promotion pass sent thirty whole records instead
            # of thirty patches on 2026-12-05. Wholesale replacement is what
            # nearly destroyed six records on chapter 8.
            patch = not (c.get("source") or c.get("evidence"))
            if cid in by_id:
                old = base["claims"][by_id[cid]]
                incoming = {**old, **c} if patch else c
                changed = sorted({k for k in set(old) | set(incoming)
                                  if old.get(k) != incoming.get(k)})
                lost = nums(old.get("claim", "")) - nums(incoming.get("claim", ""))
                gained = nums(incoming.get("claim", "")) - nums(old.get("claim", ""))
                base["claims"][by_id[cid]] = incoming
                replaced.append((cid, bp.parent.name, changed, lost, gained, patch))
            elif patch:
                print(f"  PROBLEM {cid} ({bp.parent.name}): a patch with no "
                      f"source and no evidence, for an id not in the base file. "
                      f"A new record needs its own source, lines, anchor and quote.")
                problems += 1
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

    # Two records may share a (doc_id, lines) anchor when the line is long
    # enough to hold two findings AND their quotes do not overlap. SCHEMA.md
    # was widened to that rule on 2026-12-04; it had said abstract-only
    # documents alone, while the applied rule had always been the broader one,
    # because a full-text content.lines line is usually a whole paragraph.
    # Nothing checked this, and a corrections pass found two collisions that
    # each sat in a different agent's block, so neither agent could see them.
    # Reported as a warning, not a failure, because the overlap is the part
    # that matters and this cannot see the quotes' offsets in the line.
    anchors = collections.defaultdict(list)
    for c in base["claims"]:
        ev = c.get("evidence") or {}
        # str() on both halves: an abstract-only record's doc_id is numeric and
        # is written unquoted in four of this project's research files, so it
        # loads as an int. Sorting the resulting dict blew up with "'<' not
        # supported between instances of 'int' and 'str'" and took the whole
        # merge down, in the shared-anchor report rather than in the merge, so
        # the failure pointed nowhere near the cause.
        # Key on each LINE, not on the lines string. Keying on the string
        # misses a partial overlap: "L41,L57" and "L41" are different strings
        # and the same line, so a genuine duplicate pair on L41 was invisible
        # to this report while it listed 37 other shared anchors. Found on
        # 2026-12-05 by a pass that computed the offsets by hand.
        for one in re.split(r"[,;]", str(ev.get("lines") or "")):
            one = one.strip()
            if one:
                anchors[(str(c.get("source", {}).get("doc_id")), one)].append(
                    c["id"])
        continue
    for (doc, lines), ids in sorted(anchors.items()):
        if len(ids) > 1:
            print(f"note: shared anchor {doc} {lines}: {', '.join(sorted(ids))}"
                  f" (legitimate only if the quotes do not overlap and each of"
                  f" these records declares the others; check the offsets)")

    for cid, who, changed, lost, gained, patch in sorted(replaced):
        how = "patched " if patch else "replaced"
        print(f"  {how} {cid} ({who}) fields={','.join(changed) or 'none'}")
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
    for bp in block_paths:
        marker = bp.with_suffix(bp.suffix + ".merged")
        marker.write_text(f"merged into {base_path.name}\n")
    print(f"marked {len(block_paths)} block(s) as merged")

    # references.bib is derived from the research files, so it must never be
    # allowed to drift from them. It drifted seven times on 2026-12-05: every
    # merge that added a record or changed a source left the bibliography stale,
    # CI failed on `build_bib.py --check` before it ever reached the render, and
    # the author found out by email. Rebuilding it here is the fix, because the
    # thing that invalidates it is exactly this write.
    bib = subprocess.run(
        [sys.executable, str(pathlib.Path(__file__).parent / "build_bib.py")],
        capture_output=True, text=True)
    print((bib.stdout or bib.stderr).strip().splitlines()[-1]
          if (bib.stdout or bib.stderr).strip() else "build_bib.py: no output")
    if bib.returncode != 0:
        print("REBUILDING references.bib FAILED. Commit nothing until it is "
              "resolved: CI checks the bibliography before it renders.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
