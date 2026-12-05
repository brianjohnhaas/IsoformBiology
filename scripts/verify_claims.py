#!/usr/bin/env python3
"""Verify that every audit quote in research/*.yml really appears in its source.

For each claim: re-reads the cited line range from the paperclip corpus and
asserts the stored quote is a byte-exact substring (whitespace collapsed only --
NO Unicode folding, so a typed ' where the source has U+2032 fails, as it should).
Also checks quote length, anchor/doc_id agreement, and ID uniqueness.

This is the gate that makes a claim citable. A claim that fails here is either
mis-anchored or was written from memory; both are disqualifying.

Usage:
    python3 scripts/verify_claims.py                  # all areas
    python3 scripts/verify_claims.py research/09-catalogs.yml
Exit status 1 if any claim fails.
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_QUOTE_WORDS = 25


def norm(s: str) -> str:
    """Collapse whitespace only. Deliberately no Unicode normalization."""
    return re.sub(r"\s+", " ", s).strip()


def corpus_root(doc_id: str) -> str:
    """Which paperclip directory holds this document.

    The corpus is not only papers. It holds FDA regulatory documents under
    /fda, clinical trial records under /trials, and protein entries under
    /proteins, and a claim may legitimately cite any of them. This function
    existed implicitly as the hardcoded string "/papers", which meant every
    quote taken from an approval letter, a review memo or a trial record was
    reported as QUOTE NOT FOUND. Eight such claims were flagged on one chapter,
    all eight byte-exact, and the risk was that someone would resolve the
    failure by deleting the best primary sources in the chapter.

    The `tri_` prefix was missing for the same reason, and it cost more than a
    false alarm. Trial records from the registries other than ClinicalTrials.gov
    carry that prefix: the European CTIS, ISRCTN, jRCT and the WHO platform. A
    research agent found that the only quantified endpoint wording for one trial
    sat in its CTIS record, read it, confirmed it byte-exact, and then could not
    record the claim because this function sent the verifier to /papers. The
    record went into a leads block instead, with the diagnosis attached.
    """
    if doc_id.startswith("fda_"):
        return "/fda"
    if doc_id.startswith("NCT") or doc_id.startswith("tri_"):
        return "/trials"
    if re.fullmatch(r"[OPQ][0-9][A-Z0-9]{3}[0-9](-\d+)?", doc_id):
        return "/proteins"
    if doc_id.startswith("usr_"):
        return CLIPBOARD_ROOT
    return "/papers"


# Documents the user supplied as PDFs live in their private paperclip clipboard
# rather than in the public corpus, and carry usr_ identifiers. They are real
# full text and a claim may cite them, but two things differ. The folder is part
# of the path, and `cat --lines` answers "Document not found" on them while
# `grep` works. So a clipboard quote is checked by searching the document for it
# instead of reading the cited line and testing containment, which also confirms
# the quote sits on the line the record claims. Quotes containing parentheses
# cannot be checked this way: paperclip's grep does not honour -F for them.
CLIPBOARD_ROOT = "/clipboard/braf"


_CLIP_DOC_CACHE: dict[str, dict[int, str]] = {}


def _clipboard_line(doc_id: str, n: int) -> str:
    """One labelled line of a clipboard document.

    `cat --lines N-N` answers "Document not found" on a clipboard document while
    working on a corpus one, and the difference is silent, so anything built on
    `--lines` has to special-case these. Bare `cat` with no flags returns the
    whole document with its `L<n>:` labels intact, which is the documented
    reader for them, so the document is read once and split by label.

    This is why `check_claim_digits.py` could not see the clipboard documents at
    all: it reads through `fetch`, and `fetch` went down the `--lines` path. The
    four PDFs that settled the BRAF mechanism live here, so the chapter resting
    on them was the one chapter the digit check could not look at.
    """
    if doc_id not in _CLIP_DOC_CACHE:
        res = subprocess.run(
            ["paperclip", "cat",
             f"{CLIPBOARD_ROOT}/{doc_id}/content.lines"],
            capture_output=True, text=True, timeout=180,
        )
        if res.returncode != 0 or not LABEL.search(res.stdout):
            raise RuntimeError(
                f"could not read clipboard document {doc_id}: "
                f"{norm(res.stderr or res.stdout)[:120]!r}")
        by_label: dict[int, str] = {}
        current = None
        for line in res.stdout.splitlines():
            m = re.match(r"^L(\d+):(.*)$", line)
            if m:
                current = int(m.group(1))
                by_label[current] = m.group(2)
            elif current is not None:
                by_label[current] += " " + line
        _CLIP_DOC_CACHE[doc_id] = by_label
    doc = _CLIP_DOC_CACHE[doc_id]
    text = doc.get(n, "")
    _LINE_CACHE[(doc_id, n)] = text
    return text


def clipboard_quote(doc_id: str, lines: str, quote: str) -> tuple[bool, str]:
    """Is `quote` in this clipboard document, and on which line label."""
    res = subprocess.run(
        ["paperclip", "grep", "-n", "-F", quote,
         f"{CLIPBOARD_ROOT}/{doc_id}/content.lines"],
        capture_output=True, text=True, timeout=120,
    )
    labels = re.findall(r"^L(\d+):", res.stdout or "", re.M)
    return bool(labels), ",".join(f"L{x}" for x in labels)


_FIRST_LABEL: dict[str, int] = {}


def first_label(doc_id: str) -> int:
    """The line label the document starts at, which is not always 1.

    `cat --lines N-N` addresses lines by POSITION while `lines:` in a claim
    record, the anchor URL and `grep -n` all use the document's own LABEL.
    Most documents label the first line L1 and the two agree. Some FDA
    documents start at L0, so every label is one ahead of its position and a
    position-based read silently returns the wrong line. That reported five
    byte-exact quotes as QUOTE NOT FOUND.
    """
    if doc_id not in _FIRST_LABEL:
        res = subprocess.run(
            ["paperclip", "cat",
             f"{corpus_root(doc_id)}/{doc_id}/content.lines", "--lines", "1-1"],
            capture_output=True, text=True, timeout=120,
        )
        m = re.match(r"\s*L(\d+):", res.stdout or "")
        _FIRST_LABEL[doc_id] = int(m.group(1)) if m else 1
    return _FIRST_LABEL[doc_id]


def line_numbers(lines: str) -> list[int]:
    """'L12-L18' or 'L12,L14' to [12..18] or [12, 14]."""
    nums: list[int] = []
    for part in lines.replace("L", "").split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            nums.extend(range(int(a), int(b) + 1))
        else:
            nums.append(int(part))
    return nums


def grep_quote_lines(doc_id: str, quote: str) -> list[int] | None:
    """Which line labels does `paperclip grep -n` put this quote on?

    This exists because **`paperclip cat --lines N-N` and `paperclip grep -n` do
    not always agree on line numbers within one document.** On the FDA label
    `fda_bc9a956fb517` the two agree up to about line 1000 and then drift by
    one, so `cat --lines 1331-1331` returns the text labelled `L1332`. A record
    anchored with grep therefore fails a verifier that reads with cat, through
    no fault of the record.

    Two records were found that way on 2026-12-05, and only because the quote
    test had stopped reading one line either side: the padding had been quietly
    compensating for the drift. So the padding was covering two different
    things, a quote split across a line boundary and a corpus addressing bug,
    and removing it exposed the second.

    `paperclip grep` cannot match a pattern containing parentheses, so the
    longest parenthesis-free run of the quote is used as the locator. Returns
    None when no usable locator exists or the grep found nothing.
    """
    runs = [s.strip() for s in re.split(r"[()]", quote)]
    locator = max(runs, key=len) if runs else ""
    if len(locator.split()) < 4:
        return None
    res = subprocess.run(
        ["paperclip", "grep", "-n", "-F", locator,
         f"{corpus_root(doc_id)}/{doc_id}/content.lines"],
        capture_output=True, text=True, timeout=180)
    hits = [int(x) for x in re.findall(r"^L(\d+):", res.stdout, re.M)]
    return hits or None


def fetch(doc_id: str, lines: str, pad: bool = True) -> str:
    """Return the text of the cited lines. `lines` is 'L12-L18' or 'L12,L14'.

    `pad` reads one line either side as well, because the extractor can split a
    quote across a line boundary. **Padding widens what counts as a match, so a
    caller testing whether a quote is on its cited lines must pass
    `pad=False`.** Before 2026-12-05 there was no switch and the only caller
    took the padded text, which meant a quote living entirely on an uncited
    neighbour verified clean: a record citing L138,L140 was silently checked
    against L139 too. A corrections agent found a real record doing exactly
    that. The quote test now tries the cited lines first and reports a
    padding-only match as a defect to be fixed by widening `lines:`, which is
    what the record should have said in the first place.
    """
    nums = line_numbers(lines)
    if not nums:
        return ""
    off = first_label(doc_id) - 1
    # Padded neighbours are speculative: on a one-line abstract they do not
    # exist at all, so a miss on one is not a failed read.
    wanted = (sorted({n for x in nums for n in (x - 1, x, x + 1)}) if pad
              else sorted(set(nums)))
    chunks, got, last_err = [], 0, ""
    for n in [x - off for x in wanted if x - off >= 1]:
        try:
            chunks.append(_read_line(doc_id, n))
            got += 1
        except RuntimeError as exc:
            last_err = str(exc)
    if not got:
        raise RuntimeError(
            f"no requested line of {doc_id} could be read ({lines}): {last_err}")
    return norm(" ".join(chunks))


_LINE_CACHE: dict[tuple[str, int], str] = {}

# A real read carries this. A failed one does not, and exits zero anyway.
LABEL = re.compile(r"^L\d+:", re.M)


# Only these exact bracketed forms are paperclip's own; document text does not
# open a line with them. Keeping the test this narrow matters: a first attempt
# kept only `L<n>:`-labelled lines and silently dropped the body of every trial
# record, because a trial's content.lines labels its first line and leaves the
# rest of the YAML unlabelled. That turned one good chapter 12 claim red.
TRUNCATED = re.compile(r"^\[\d+ more lines not shown\]\s*$")
NOISE = re.compile(r"^\[(?:\d+(?:\.\d+)?ms|stderr)\]")
LABEL_PREFIX = re.compile(r"^L\d+:\s?")


def _text_only(out: str) -> str:
    """The document's own text, with paperclip's framing stripped off.

    `paperclip cat` prefixes every line `L<n>: ` and then appends hints of its
    own: `[2041 more lines not shown]`, example commands, a timing line. All of
    that was being cached and returned as part of the line, so it sat in the
    haystack that `verify_claims` matches a stored quote against and that
    `check_claim_digits` searches for a claim's figures.

    **A claim whose figure happened to be the number inside
    `[2041 more lines not shown]`, or the line number in the `L<n>:` label
    itself, therefore passed on text the document does not contain.** The label
    case is the worse one: a record citing line 1322 and claiming the figure
    1,322 would verify against the label of its own citation.

    Found on 2026-12-05 by an agent that checked *why* each of 29 figures
    matched rather than only that it matched, after noticing a third such blind
    spot (a bibliography marker in `[n]` form). The label is still the test of
    whether the read succeeded; it just no longer counts as content.
    """
    keep = []
    for ln in out.splitlines():
        if TRUNCATED.match(ln):
            break            # everything after this is paperclip's hint block
        if NOISE.match(ln):
            continue
        keep.append(LABEL_PREFIX.sub("", ln, count=1))
    return "\n".join(keep)


def _read_line(doc_id: str, n: int) -> str:
    """One line of one document, cached, with a failed read raised not swallowed.

    Two things this gets right that the inline version did not.

    It tells a failed read from an empty line. The old code appended whatever
    came back, so a failed read looked exactly like a line that does not contain
    the quote: `verify_claims.py` reported a perfectly good claim as a mismatch
    and `check_claim_digits.py` reported every number in it as absent from its
    source. A read failure is an infrastructure problem and has to be told apart
    from a finding, so it raises.

    The return code is not the test, and this is the part worth knowing. On a
    document that does not exist, `paperclip cat` **exits zero** and prints only
    a timing line like `[54ms]`. Checking `returncode` alone therefore catches
    nothing, which is how the defect survived being "fixed" once already. A real
    read always carries an `L<number>:` label, so the label is the test, and the
    return code is checked as well for the throttled case.

    This raises per line and `fetch` decides what that means, because a single
    missing line is usually not a failure. `fetch` asks for one line either side
    of the cited range on purpose, and on a one-line abstract those neighbours
    do not exist: raising on the first of them took 12 of chapter 12's 137
    claims from passing to failing when this check was first written this way.
    A read has failed only when no requested line came back labelled.

    And it caches. A chapter's records cite the same paragraph from several
    records, and each line was being fetched once per record: on chapter 7 that
    was about three reads per claim over 388 claims, most of them repeats.
    """
    key = (doc_id, n)
    if key in _LINE_CACHE:
        return _LINE_CACHE[key]
    if doc_id.startswith("usr_"):
        return _clipboard_line(doc_id, n)
    # A single --lines N returns a section index on some documents, so always
    # request a range, even a degenerate one.
    res = subprocess.run(
        ["paperclip", "cat",
         f"{corpus_root(doc_id)}/{doc_id}/content.lines",
         "--lines", f"{n}-{n}"],
        capture_output=True, text=True, timeout=120,
    )
    if res.returncode != 0:
        raise RuntimeError(
            f"paperclip cat exited {res.returncode} for {doc_id} line {n}: "
            f"{norm(res.stderr or res.stdout)[:200]}")
    if not LABEL.search(res.stdout):
        raise RuntimeError(
            f"no L<n>: label in the read of {doc_id} line {n}; the document or "
            f"the line is not there, or the read was throttled. Output was: "
            f"{norm(res.stdout)[:120]!r}")
    _LINE_CACHE[key] = _text_only(res.stdout)
    return _LINE_CACHE[key]


def main() -> int:
    try:
        import yaml
    except ImportError:
        print("Needs pyyaml:  pip install --user pyyaml", file=sys.stderr)
        return 2

    targets = (
        [pathlib.Path(a) for a in sys.argv[1:]]
        if len(sys.argv) > 1
        else sorted((ROOT / "research").glob("*.yml"))
    )

    total = problems = patches = 0
    seen_ids: dict[str, str] = {}

    for path in targets:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        claims = doc.get("claims") or []
        print(f"\n=== {path.name}: {len(claims)} claims ===")
        for c in claims:
            total += 1
            cid = c.get("id", "<no id>")
            fails = []

            if cid in seen_ids:
                fails.append(f"duplicate id (also in {seen_ids[cid]})")
            seen_ids[cid] = path.name

            ev = c.get("evidence") or {}
            src = c.get("source") or {}

            # A PATCH: a record carrying neither source nor evidence, which a
            # corrections or promotion pass writes when it changes only a note.
            # merge_blocks.py applies its named keys and leaves the rest, so the
            # record in the research file keeps its source, quote and anchor and
            # there is nothing here to verify.
            #
            # This block exists because its absence pushed an agent toward the
            # dangerous form. The patch form is the SAFE one, since it cannot
            # overwrite a field it does not carry, but it made this script
            # report one problem per patch, so a pass with thirty note-only
            # amendments either accepted thirty false failures or sent thirty
            # whole records instead. The second is what nearly destroyed six
            # records on chapter 8, and merge_blocks.py's docstring says so. A
            # verifier that penalises the safe form is a verifier that causes
            # the accident it cannot see.
            if not src and not ev:
                if not c.get("id"):
                    print(f"  [X] <no id>\n        a patch with no id")
                    problems += 1
                else:
                    patches += 1
                continue

            quote = norm(str(ev.get("quote", "")))
            lines = str(ev.get("lines", ""))
            doc_id = str(src.get("doc_id", ""))

            if not quote:
                fails.append("no audit quote")
            if len(quote.split()) > MAX_QUOTE_WORDS:
                fails.append(f"quote is {len(quote.split())} words (max {MAX_QUOTE_WORDS})")
            # Every source needs an identifier a reader can follow, but what
            # counts as one depends on the kind of document. A paper has a DOI.
            # A regulatory document has none and never will: it is cited by its
            # issuing body and its application number, which is what a reader
            # actually searches for. Demanding a DOI of an FDA review is how
            # four invented accessdata.fda.gov links got into this file, all
            # four of which returned 404.
            stype = str(src.get("source_type", "")).lower()
            doc = str(src.get("doc_id", ""))
            regulatory = (stype in {"fda", "trials", "registry"}
                          or doc.startswith(("fda_", "NCT")))
            if regulatory:
                if not src.get("url") and not (
                        src.get("journal") and src.get("authors")):
                    fails.append("regulatory source needs a url, or an issuing "
                                 "body and an application identifier")
            elif not src.get("doi") and not src.get("url"):
                fails.append("no DOI and no url")
            if not src.get("bibkey"):
                fails.append("no bibkey")
            if ev.get("text_access") not in ("full_text", "abstract_only"):
                fails.append(f"bad text_access: {ev.get('text_access')!r}")
            anchor = str(ev.get("anchor", ""))
            if doc_id and anchor and doc_id not in anchor:
                fails.append("anchor does not reference doc_id")

            if quote and lines and doc_id and len(quote.split()) <= MAX_QUOTE_WORDS:
                try:
                    if doc_id.startswith("usr_"):
                        if "(" in quote or ")" in quote:
                            fails.append("clipboard quote contains parentheses, "
                                         "which paperclip grep cannot match")
                        else:
                            found, where = clipboard_quote(doc_id, lines, quote)
                            if not found:
                                fails.append("QUOTE NOT FOUND in document")
                            elif not (set(re.findall(r"L\d+", where))
                                      & set(re.findall(r"L\d+", lines))):
                                fails.append(f"quote is at {where}, record cites {lines}")
                    elif quote not in fetch(doc_id, lines, pad=False):
                        # Only now allow the neighbours, and say so if that is
                        # what made it match: the record is under-specified.
                        if quote in fetch(doc_id, lines):
                            # Either the record is under-specified, or `cat` and
                            # `grep` disagree on this document's line numbers.
                            # Ask grep, which is what the record was anchored
                            # with, before calling it a defect.
                            hits = grep_quote_lines(doc_id, quote)
                            cited = set(line_numbers(lines))
                            if hits is None:
                                fails.append(
                                    "quote matches only with an uncited "
                                    "neighbouring line, and grep cannot locate "
                                    f"it to confirm; check by hand against {lines}")
                            elif not (set(hits) & cited):
                                fails.append(
                                    f"quote is at L{hits[0]}, record cites {lines}")
                        else:
                            fails.append("QUOTE NOT FOUND in cited lines")
                except Exception as exc:  # noqa: BLE001
                    fails.append(f"could not read source: {exc}")

            if fails:
                problems += 1
                print(f"  [X] {cid}")
                for f in fails:
                    print(f"        {f}")

    checked = total - patches
    print(f"\n{checked} claims checked, {problems} with problems."
          + (f" {patches} note-only patch(es) carried no source or evidence "
             f"and were skipped." if patches else ""))
    if problems:
        print("Fix or drop every flagged claim. A claim that fails here is not citable.")

    # Cross-file bibliography consistency. A paper cited from two chapters under
    # two bibkeys becomes two entries in references.bib and two numbers in the
    # rendered book, which reads as two different sources.
    if len(targets) > 1:
        problems += check_bibkeys(targets)

    return 1 if problems else 0


def check_bibkeys(targets: list[pathlib.Path]) -> int:
    import yaml

    by_doi: dict[str, set[str]] = {}
    by_key: dict[str, set[str]] = {}
    where: dict[tuple[str, str], set[str]] = {}

    for path in targets:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for c in doc.get("claims") or []:
            src = c.get("source") or {}
            doi = str(src.get("doi", "")).strip().lower()
            key = str(src.get("bibkey", "")).strip()
            if not doi or not key:
                continue
            by_doi.setdefault(doi, set()).add(key)
            by_key.setdefault(key, set()).add(doi)
            where.setdefault((doi, key), set()).add(path.name)

    bad = 0
    for doi, keys in sorted(by_doi.items()):
        if len(keys) > 1:
            bad += 1
            files = sorted({f for k in keys for f in where[(doi, k)]})
            print(f"\n  [bibkey] one DOI, {len(keys)} keys: {doi}")
            print(f"           keys: {', '.join(sorted(keys))}")
            print(f"           in:   {', '.join(files)}")
    for key, dois in sorted(by_key.items()):
        if len(dois) > 1:
            bad += 1
            print(f"\n  [bibkey] one key, {len(dois)} DOIs: {key}")
            print(f"           dois: {', '.join(sorted(dois))}")

    shared = sum(1 for d, k in by_doi.items() if len(where[(d, next(iter(k)))]) > 1)
    print(f"\n{len(by_doi)} distinct sources, {shared} cited from more than one area.")
    if bad:
        print(f"{bad} bibkey conflict(s). Resolve before building references.bib.")
    else:
        print("Bibkeys are consistent: every DOI has one key and every key one DOI.")
    return bad


if __name__ == "__main__":
    sys.exit(main())
