#!/usr/bin/env python3
"""Check that the words and numbers drawn inside a figure come from a claim.

Every other gate reads the chapters. Nothing read the figures, and three
separate defects got through because of it: a funnel bar labelled with a number
that appears in no record, obtained by applying one record's percentage to a
population its own note forbids; a caption asserting an absence the chapter
refutes forty lines later; and a panel publishing five label strings whose only
source is a stored `evidence.quote`, which SCHEMA.md says is audit-only and is
never published. A figure is published prose. It needs the same licence.

Two haystacks, and keeping them apart is the whole design. This project has now
been bitten three times by a gate whose haystack was wider than the thing it
licensed, most recently when a plan's own figure check searched claim, topic
*and note* text and so certified note-only figures as claim-backed.

  LICENSING haystack: `claim`, `topic`, and `source.title`. Only these can
  license a string for publication.
  AUDIT-ONLY haystack: `evidence.quote` and `note`. A string found only here is
  the defect, not the licence.

So a token drawn in a figure is:
  - fine, if the licensing haystack has it;
  - a failure, if only the audit-only haystack has it, and the message says
    which record and which field, because that is the case a human must judge;
  - a failure if it is a number no record holds anywhere;
  - a warning if it is a name-shaped token no record holds anywhere, since a
    figure may legitimately label an axis with a word the records never use.

One token is exempt without a declaration: this project's own record ids, which
some figures draw as a provenance label. A record id is a pointer into this
repository rather than any source's words.

A genuine exception is declared in the figure script itself, on one line:

    # fig-text-ok: 100  percentage axis maximum, structural

Usage:
    python3 scripts/check_fig_text.py [scripts/fig_*.py ...]
Exit 1 on any failure.
"""
from __future__ import annotations

import ast
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Calls whose string arguments are drawn on the canvas.
TEXT_CALLS = {
    "text", "annotate", "set_title", "set_xlabel", "set_ylabel", "suptitle",
    "set_xticklabels", "set_yticklabels", "bar_label", "figtext", "title",
    "xlabel", "ylabel", "legend", "set_label",
}

# Strings that are matplotlib's vocabulary rather than the book's.
STYLE_WORDS = {
    "center", "centre", "top", "bottom", "left", "right", "baseline", "middle",
    "italic", "normal", "bold", "medium", "light", "dark", "round", "butt",
    "none", "white", "black", "surface", "series", "neutral", "ink", "muted",
    "rule", "grid", "axes", "both", "x", "y", "upper", "lower", "best", "data",
    "offset points", "offset pixels", "-", "--", ":", "", " ", "Agg", "svg",
    "w", "k", "r", "g", "b", "c", "m", "equal", "box", "off", "on", "out",
    "in", "horizontal", "vertical", "edge", "tight", "expand", "anchor",
}

HEX = re.compile(r"^#[0-9a-fA-F]{3,8}$")
# A number worth checking: two or more digits, or any decimal.
NUMBER = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)+(?![\w])|(?<![\w.])\d{2,}(?![\w.])")
# A name-shaped token: letters and digits mixed, or an upper-case run with a
# hyphen, which is what a gene, a protein form or an instrument looks like.
NAMEY = re.compile(r"\b(?=[A-Za-z0-9-]*[0-9])(?=[A-Za-z0-9-]*[A-Za-z])"
                   r"[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*\b")
OKLINE = re.compile(r"#\s*fig-text-ok:\s*(\S+)")


def norm(s: str) -> str:
    return s.replace(",", "").replace(" ", "").replace(" ", "")


def tokens(text: str) -> set[str]:
    """Distinctive tokens in a string, names taken out before numbers.

    Without the removal, the record id TECH-010 yields a bogus number 010,
    because the hyphen is not a word character and the lookbehind lets the
    digits through. That produced eleven false failures on first run.
    """
    names = set(NAMEY.findall(text))
    rest = NAMEY.sub(" ", text)
    return {norm(t) for t in names | set(NUMBER.findall(rest))}


def haystacks() -> tuple[set[str], dict[str, list[str]], set[str]]:
    """Return (licensing tokens, audit-only token -> record ids, record ids)."""
    lic: list[str] = []
    audit: dict[str, list[str]] = {}
    ids: set[str] = set()
    for p in sorted((ROOT / "research").glob("*.yml")):
        doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        if not isinstance(doc, dict):
            continue
        for c in doc.get("claims") or []:
            src = c.get("source") or {}
            ids.add(str(c.get("id", "")))
            lic.append(" ".join(str(c.get(f, "")) for f in ("claim", "topic")))
            lic.append(str(src.get("title", "")))
            ev = c.get("evidence") or {}
            quotes: list[str] = []
            if isinstance(ev, dict):
                quotes.append(str(ev.get("quote", "")))
            elif isinstance(ev, list):
                quotes += [str(e.get("quote", "")) for e in ev
                           if isinstance(e, dict)]
            blob = " ".join(quotes) + " " + str(c.get("note", ""))
            rid = str(c.get("id", "?")) + " in " + p.name
            for tok in tokens(blob):
                audit.setdefault(tok, []).append(rid)
    return tokens(norm(" ".join(lic))), audit, ids


def drawn_strings(path: pathlib.Path) -> list[str]:
    """Every literal in the file that plausibly reaches the canvas.

    Numbers inside an upper-case data table count, and that is not a detail.
    The defect this gate was written for was a funnel bar labelled 200, and 200
    was an `int` in a module-level tuple, not a string. A first version of this
    gate read only string literals, passed that case, and was caught by a
    negative control that injected a fabricated count into the same table. A
    figure's numbers are mostly not spelled as text.
    """
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found: list[str] = []

    def strings_in(node: ast.AST, numbers: bool = False) -> list[str]:
        out = []
        for sub in ast.walk(node):
            if not isinstance(sub, ast.Constant):
                continue
            if isinstance(sub.value, str):
                out.append(sub.value)
            elif numbers and isinstance(sub.value, (int, float)) and not (
                    isinstance(sub.value, bool)):
                out.append(repr(sub.value))
        return out

    for node in ast.walk(tree):
        # 1. arguments to a text-drawing call
        if isinstance(node, ast.Call):
            fn = node.func
            name = fn.attr if isinstance(fn, ast.Attribute) else (
                fn.id if isinstance(fn, ast.Name) else "")
            if name in TEXT_CALLS:
                for a in list(node.args) + [k.value for k in node.keywords
                                            if k.arg in ("label", "s", "text")]:
                    found += strings_in(a)
        # 2. module-level data constants, where label tables live
        if isinstance(node, ast.Assign):
            tgts = [t.id for t in node.targets if isinstance(t, ast.Name)]
            if tgts and all(t.isupper() for t in tgts):
                if isinstance(node.value, (ast.List, ast.Tuple, ast.Dict,
                                           ast.Set)):
                    found += strings_in(node.value, numbers=True)
    return found


def main(argv: list[str]) -> int:
    paths = [pathlib.Path(a) for a in argv[1:]] or sorted(
        (ROOT / "scripts").glob("fig_*.py"))
    lic, audit, record_ids = haystacks()
    fails: list[str] = []
    warns: list[str] = []

    for path in paths:
        if not path.exists():
            fails.append(f"{path}: not found")
            continue
        src = path.read_text(encoding="utf-8")
        allowed = {norm(m) for m in OKLINE.findall(src)}
        seen_num: set[str] = set()
        seen_name: set[str] = set()
        for s in drawn_strings(path):
            if s.strip().lower() in STYLE_WORDS or HEX.match(s.strip()):
                continue
            if s.strip().startswith(("%", "{")) or "/" in s:
                continue
            for t in tokens(s):
                (seen_num if t[0].isdigit() else seen_name).add(t)
        for tok in sorted(seen_num | seen_name):
            if tok in allowed or tok in lic:
                continue
            if tok in record_ids:
                # The book's own record identifier, drawn as a provenance
                # label. It is a pointer into this project, not a source's
                # words, so it needs no claim to license it.
                continue
            where = audit.get(tok)
            if where:
                fails.append(
                    f"{path.name}: drawn text has {tok!r}, which no claim "
                    f"holds; it is in the audit-only text of "
                    f"{', '.join(sorted(set(where))[:3])}. A stored quote and "
                    f"a note are never published.")
            elif tok in seen_num:
                fails.append(
                    f"{path.name}: drawn text has the number {tok!r}, which "
                    f"appears in no record at all.")
            else:
                warns.append(
                    f"{path.name}: drawn text has {tok!r}, which appears in no "
                    f"record. Fine for an axis word, wrong for a name.")

    for w in warns:
        print("warning: " + w)
    for f in fails:
        print("FAIL: " + f)
    print(f"\n{len(paths)} figure script(s); {len(fails)} failure(s), "
          f"{len(warns)} warning(s).")
    if fails:
        print("A figure is published prose. Either cite a claim that holds the "
              "string, or take it out of the figure.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
