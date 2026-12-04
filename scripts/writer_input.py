#!/usr/bin/env python3
"""Build one writer input file per writer, straight from a research YAML file.

Why this exists rather than scripts/claims_digest.py: the digest prints the
claim, the topic, the bibkey and the figure idea, and prints `note:` only for
leads. Every record in these files carries a note, and the note is usually the
reason a number cannot be stated as simply as it looks - the denominator it
belongs to, the tier of the source, whether two papers share a laboratory. A
writer given the digest cannot see any of that and confidently states what the
note forbids. Both failures were made on this book: a writer presented a
shared-author series as independent corroboration, and a later pass dropped
the leads, so the synthesis saying what a passage was FOR reached nobody.

So this emits claim, topic, bibkey, year, text_access, confidence, note and
figure_idea, withholds evidence.quote, evidence.lines and evidence.anchor, and
appends the leads routed to each section, labelled as project commentary.

Usage:
    python3 scripts/writer_input.py 07-neuro-mendelian \
        research/drafts/ch07/routes.json /path/to/outdir
"""
from __future__ import annotations

import json
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

HEADER = """# {area}: writer input
# Built by scripts/writer_input.py from research/{area}.yml
#
# The audit quotes and line anchors are withheld by design. Write from the
# CLAIM sentences, which are already this project's own prose.
#
# PREPRINT on the header line means the source has not been through peer
# review. Say so in the prose, as the rest of the book does, rather than
# presenting the number as settled.
#
# A NOTE is the research pass's own commentary on the record above it. It is
# NOT citable and NOT a source. Use it to decide what a sentence may not say.
# A number, a date or a qualifier that appears ONLY in a note or a lead must
# not appear in your prose. If you want one, say so in your hand-back and
# leave it out.
"""

LEAD_HEADER = """
## Leads for this section

Project commentary from the research pass, not source text and not citable.
The leads say what a passage is for, which sources are missing, and which
numbers were read but never recorded. Nothing here may be asserted in prose.
"""


def wrap(label: str, text: str, width: int = 78) -> list[str]:
    words = " ".join(str(text).split()).split()
    if not words:
        return []
    lines, cur = [], label
    indent = " " * 2
    for w in words:
        if len(cur) + 1 + len(w) > width and cur.strip() != label.strip():
            lines.append(cur)
            cur = indent + w
        else:
            cur = cur + (" " if cur.strip() else "") + w if cur != label else label + " " + w
    lines.append(cur)
    return lines


def render_record(c: dict) -> str:
    src, ev = c.get("source", {}), c.get("evidence", {})
    head = (f"[{c['id']}] @{src.get('bibkey','NO-BIBKEY')} ({src.get('year','?')}) "
            f"{ev.get('text_access','?')} conf={c.get('confidence','?')}"
            + (" PREPRINT" if src.get("preprint") else ""))
    out = [head]
    out += wrap("  CLAIM:", c.get("claim", ""))
    if c.get("note"):
        out += wrap("  NOTE (not citable):", c["note"])
    if c.get("figure_idea"):
        out += wrap("  FIGURE:", c["figure_idea"])
    return "\n".join(out)


def main() -> int:
    area, routes_path, outdir = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
    cfg = json.loads(pathlib.Path(routes_path).read_text())
    data = yaml.safe_load((ROOT / "research" / f"{area}.yml").read_text())
    claims, leads = data["claims"], data.get("leads") or []
    outdir.mkdir(parents=True, exist_ok=True)

    by_id = cfg.get("by_id", {})
    routes = [(s, [k.lower() for k in ks]) for s, ks in cfg["routes"]]
    sections: dict[str, list[dict]] = {}
    unrouted = []
    for c in claims:
        sec = by_id.get(c["id"])
        if sec is None:
            low = c["topic"].lower()
            sec = next((s for s, ks in routes if any(k in low for k in ks)), None)
        if sec is None:
            unrouted.append((c["id"], c["topic"]))
        else:
            sections.setdefault(sec, []).append(c)

    if unrouted:
        print(f"{len(unrouted)} UNROUTED RECORD(S):")
        for cid, topic in unrouted:
            print(f"    {cid}  {topic}")

    lead_map = cfg.get("leads", {})
    shared = lead_map.get("_all", [])
    written = 0
    for group, secs in sorted(cfg["groups"].items()):
        recs, lead_ix = [], list(shared)
        for s in secs:
            recs += sections.get(s, [])
            lead_ix += lead_map.get(s, [])
        body = [HEADER.format(area=area)]
        topic = None
        for c in recs:
            if c["topic"] != topic:
                topic = c["topic"]
                body.append(f"\n## {topic}\n")
            body.append(render_record(c) + "\n")
        seen, uniq = set(), []
        for i in lead_ix:
            if i not in seen:
                seen.add(i)
                uniq.append(i)
        if uniq:
            body.append(LEAD_HEADER)
            for i in uniq:
                lead = leads[i]
                body.append("\n".join(wrap(f"- LEAD {i}:", lead.get("note", ""))))
                body.append("\n".join(wrap("  WHY:", lead.get("why", ""))) + "\n")
        text = "\n".join(body)
        (outdir / f"{group}.md").write_text(text)
        written += len(recs)
        print(f"{group:4} {'+'.join(secs):28} {len(recs):3} records "
              f"{len(uniq):3} leads {len(text.split()):6} words")

    print(f"\n{len(claims)} records in {area}.yml, {written} routed, "
          f"{len(leads)} leads held, {len(cfg.get('leads_dropped', {}))} dropped")
    return 1 if unrouted or written != len(claims) else 0


if __name__ == "__main__":
    sys.exit(main())
