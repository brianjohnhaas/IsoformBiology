#!/usr/bin/env python3
"""Mechanical checks on chapter prose.

The book is written impersonally, and impersonal prose drifts toward dry by
default. These checks exist because that drift is gradual and invisible from
inside a single chapter: nobody notices the mean sentence creeping from 18 to 26
words, and by then the book reads like a review article.

What is checked:
  - mean sentence length (target < 19 words)
  - no sentence over 45 words
  - no running-prose sentence under 7 words
  - headings: no first person, banned vocabulary or em dash, and no chapter
    leaning on Wh- openers or one repeated first word

Tables are skipped: they are data, and only this gate ignores them. Headings are
stripped from the prose checks and get their own pass, because every other gate
blanks them too and for most of this book's life nothing looked at one.
  - no first person (the book has no narrator)
  - banned AI-tell vocabulary and constructions
  - no em dashes
  - no run of 4+ sentences within 2 words of each other in length

What is NOT checked: whether a section ends on a claim rather than a summary.
That one is in STYLE.md and needs a human.

Usage:
    python3 scripts/check_style.py                      # all chapters
    python3 scripts/check_style.py chapters/02-animals.qmd
Exit 1 on any failure.
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

MEAN_MAX = 19.0
MIN_SENTENCES = 20   # below this a chapter is still a stub
SENTENCE_MAX = 45
# A four- or five-word sentence placed for emphasis is the loudest mark of
# generated prose, and the mean-length rule above actively encourages them.
# Labels are exempt: list items, bolded defined terms, glossary pointers.
SENTENCE_MIN = 7
RUN_LEN = 4

# Headings. A question title is the honest one for a section that reports an
# open disagreement, so these are caps and not bans: the defect was 39 of 131
# headings opening with What/Which/How, not any single one of them.
HEAD_WH_MAX = 2          # Wh- openers per chapter
HEAD_FIRST_WORD_MAX = 3  # same opening word per chapter, articles excepted
HEAD_ARTICLES = {"the", "a", "an"}
HEAD_WH = re.compile(
    r"^(What|Which|Whether|Why|How|Where|When|Does|Who)\b", re.I)
HEADING = re.compile(r"^(#{1,4}) +(.*?)(?:\s*\{[^}]*\})?\s*$")

# The bare "I" arm needs the Roman-numeral exceptions. "MHC class I",
# "type I interferon" and "phase I" are domain vocabulary, not a narrator, and
# flagging them sent a cancer chapter back for rewriting sentences that were
# correct. Hyphenated forms (MHC-I, RIG-I) are already excluded by the
# surrounding character classes.
#
# "stage" and "Stage" were added after this arm flagged "Stage I or II" in a
# clinical section, and the writer wrote "Stage I-II" to get past it. That is a
# gate bending prose away from the standard notation its own readers use, which
# is worse than the thing the gate exists to catch: a reader who meets
# "Stage I-II" wonders whether the book means something narrower. A check that
# changes correct domain notation is a defect in the check.
FIRST_PERSON = re.compile(
    r"(?<![\w-])(?:[Ww]e|[Oo]ur|[Oo]urs|us|my|mine)(?![\w-])"
    r"|(?<![\w-])(?<!class )(?<!type )(?<!phase )(?<!grade )"
    r"(?<!stage )(?<!Stage )I(?![\w-])")
BANNED_WORDS = re.compile(
    r"\b(delve|delving|leverage[ds]?|landscape|ecosystem|tapestry|nuanced|"
    r"crucially|importantly|notably|quietly|seamless(ly)?|paradigm|"
    r"revolutioni[sz]\w*|game.chang\w+|unlock\w*|harness\w*|myriad|plethora|"
    r"testament to|underscore[sd]?|showcase[sd]?)\b", re.I)
BANNED_PHRASES = re.compile(
    r"(it is worth noting|here's the thing|in this section|let's |"
    r"in conclusion|despite these challenges|that said,|needless to say|"
    r"at the end of the day|when it comes to)", re.I)
EDITORIALISING = re.compile(
    r",\s+(highlighting|underscoring|emphasi[sz]ing|showcasing|"
    r"demonstrating the (importance|need))\b", re.I)


def prose_only(text: str) -> str:
    """Strip everything that is not the chapter's own running prose."""
    text = re.sub(r"(?s)^---.*?---", " ", text)          # yaml front matter
    text = re.sub(r"(?s)<!--.*?-->", " ", text)          # html comments
    text = re.sub(r"(?s):::.*?:::", " ", text)           # callouts and asides
    text = re.sub(r"(?s)```.*?```", " ", text)           # code
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)[^\n]*", " ", text)  # figures+captions
    # A markdown table is data, not running prose. Left in, a whole table reads
    # as one enormous sentence and trips the length cap. check_citations.py and
    # check_overlap.py do their own text handling, so the numbers and the words
    # in a table stay visible to both of them.
    text = re.sub(r"^[ \t]*\|.*$", " ", text, flags=re.M)
    text = re.sub(r"^#.*$", " ", text, flags=re.M)       # headings
    text = re.sub(r"\[@[^\]]*\]", "", text)              # citations
    text = re.sub(r"\*+", "", text)                      # emphasis markers
    # A list item is its own unit, so terminate it before unwrapping.
    text = re.sub(r"^\s*[-*+]\s+(.*?)\s*$", r"\1. ", text, flags=re.M)
    # Source is hard-wrapped. Join lines inside a paragraph, keep blank lines,
    # or every wrapped line would count as a sentence.
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)
    return text


# Periods that do not end a sentence. Without these, "C. elegans" and "et al."
# split a sentence in two, which deflates the mean and can hide an overlong
# sentence by cutting it into legal-looking halves.
ABBREV = re.compile(
    r"(?:\b(?:et al|e\.g|i\.e|cf|vs|ca|approx|no|Dr|Prof|St|Fig|Figs|Suppl"
    r"|Mr|Ms|Mrs|Jr|Sr|Inc|Ltd|ibid|viz|al)\.)"
    r"|(?:\b[A-Z]\.(?=\s*[a-z]))",          # C. elegans, A. thaliana
    re.X)
SENTINEL = "\u0001"


def sentences(text: str) -> list[str]:
    masked = ABBREV.sub(lambda m: m.group(0).replace(".", SENTINEL), text)
    parts = re.split(r"(?<=[.!?])\s+", masked)
    out = []
    for p in parts:
        p = p.replace(SENTINEL, ".").strip()
        if len(p.split()) >= 3:
            out.append(p)
    return out


POINTER = re.compile(r"^(See|Reviewed in)\b.*@", re.I)


def headings(raw: str) -> list[tuple[int, str, bool]]:
    """Every heading as (level, display text, is_callout_title).

    Code fences are skipped so a commented-out heading inside an example does
    not count. A callout title is a heading inside a ::: block; those are
    allowed to be questions, because an explanatory aside is often answering
    one, so they get the vocabulary checks and not the shape caps.
    """
    out: list[tuple[int, str, bool]] = []
    fence = False
    depth = 0
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if stripped.startswith(":::"):
            depth = depth + 1 if stripped != ":::" else max(0, depth - 1)
            continue
        m = HEADING.match(line)
        if m and m.group(2).strip():
            out.append((len(m.group(1)), m.group(2).strip(), depth > 0))
    return out


def check_headings(raw: str) -> list[str]:
    heads = headings(raw)
    fails = []

    for _, text, _ in heads:
        if FIRST_PERSON.search(text):
            fails.append(f"heading has first person: {text!r}")
        for m in BANNED_WORDS.finditer(text):
            fails.append(f"heading has banned vocabulary {m.group(0)!r}: "
                         f"{text!r}")
        if "\u2014" in text:
            fails.append(f"heading has an em dash: {text!r}")

    sections = [t for _, t, call in heads
                if not call and t.lower() != "first draft"]
    wh = [t for t in sections if HEAD_WH.search(t)]
    if len(wh) > HEAD_WH_MAX:
        fails.append(
            f"{len(wh)} headings open with What/Which/How (max "
            f"{HEAD_WH_MAX}); state the section's claim instead: "
            + "; ".join(repr(t) for t in wh[:4]))

    firsts: dict[str, list[str]] = {}
    for t in sections:
        w = t.split()[0].lower().strip(",:")
        if w not in HEAD_ARTICLES:
            firsts.setdefault(w, []).append(t)
    for w, ts in sorted(firsts.items()):
        if len(ts) > HEAD_FIRST_WORD_MAX:
            fails.append(f"{len(ts)} headings open with {w!r} (max "
                         f"{HEAD_FIRST_WORD_MAX}); vary the opening")

    return fails


def running_prose_paragraphs(text: str) -> list[str]:
    """Paragraphs that are running prose, with labels and lists left out.

    The minimum-length rule is about prose. A list item, a bolded defined term
    standing as its own label, and a "See @sec-..." pointer are all legitimately
    shorter than a sentence, so they are dropped before the rule is applied.
    """
    text = re.sub(r"(?s)^---.*?---", " ", text)
    text = re.sub(r"(?s)<!--.*?-->", " ", text)
    text = re.sub(r"(?s):::.*?:::", " ", text)
    text = re.sub(r"(?s)```.*?```", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)[^\n]*", " ", text)
    text = re.sub(r"^#.*$", " ", text, flags=re.M)
    text = re.sub(r"\[@[^\]]*\]", "", text)

    out = []
    for para in re.split(r"\n\s*\n", text):
        lines = [l for l in para.split("\n") if l.strip()]
        if not lines:
            continue
        first = lines[0].lstrip()
        if re.match(r"[-*+>|]\s|\d+\.\s", first):   # list item or table row
            continue
        if first.startswith("**"):                    # bolded defined term
            # keep the body, drop the label sentence itself
            para = re.sub(r"^\s*\*\*[^*]*\*\*\s*", "", para)
        para = re.sub(r"\*+", "", para)
        para = re.sub(r"(?<!\n)\n(?!\n)", " ", para)
        out.append(para.strip())
    return out


def check(path: pathlib.Path) -> list[str]:
    raw = path.read_text(encoding="utf-8")
    text = prose_only(raw)
    sents = sentences(text)
    fails = []

    if not sents:
        return []  # stub chapter, nothing to check yet

    lens = [len(s.split()) for s in sents]
    mean = sum(lens) / len(lens)
    # The mean and the metronomic run need a sample to mean anything. The other
    # checks do not, so a short file like the preface still gets them.
    sampled = len(sents) >= MIN_SENTENCES
    if sampled and mean >= MEAN_MAX:
        fails.append(f"mean sentence {mean:.1f} words (target < {MEAN_MAX}) "
                     f"- the prose has gone stately; break sentences up")

    for s, n in zip(sents, lens):
        if n > SENTENCE_MAX:
            fails.append(f"{n}-word sentence: {s[:90]}...")

    fails += check_headings(raw)

    for para in running_prose_paragraphs(raw):
        for s in sentences(para):
            n = len([w for w in s.split() if re.search(r"[A-Za-z0-9]", w)])
            if n < SENTENCE_MIN and not POINTER.match(s):
                fails.append(f"{n}-word sentence: {s!r} - too short to be "
                             "prose; fold it into its neighbour")

    if "—" in raw:
        fails.append(f"em dash present ({raw.count('—')}x); use a comma, "
                     "period or parentheses")

    for m in FIRST_PERSON.finditer(text):
        fails.append(f"first person {m.group(0)!r} - the book has no narrator")
        break
    for m in BANNED_WORDS.finditer(text):
        fails.append(f"banned vocabulary: {m.group(0)!r}")
    for m in BANNED_PHRASES.finditer(text):
        fails.append(f"filler phrase: {m.group(0)!r}")
    for m in EDITORIALISING.finditer(text):
        fails.append(f"participle editorialising: {m.group(0).strip()!r} "
                     "- state the specific implication or cut it")

    for i in range(len(lens) - RUN_LEN + 1 if sampled else 0):
        window = lens[i:i + RUN_LEN]
        if max(window) - min(window) <= 2:
            fails.append(f"{RUN_LEN} consecutive sentences of length "
                         f"{window} - metronomic; vary one")
            break

    return fails


def main() -> int:
    targets = ([pathlib.Path(a).resolve() for a in sys.argv[1:]]
               or [ROOT / "index.qmd"]
               + sorted((ROOT / "chapters").glob("*.qmd"))
               + sorted((ROOT / "walkthroughs").glob("*.qmd")))

    total = 0
    for path in targets:
        if not path.exists():
            continue
        fails = check(path)
        text = prose_only(path.read_text(encoding="utf-8"))
        sents = sentences(text)
        if not sents:
            continue
        lens = [len(s.split()) for s in sents]
        status = "FAIL" if fails else "ok"
        rel = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        print(f"{status:4s} {rel}  "
              f"({len(sents)} sentences, mean {sum(lens)/len(lens):.1f})")
        for f in fails:
            print(f"       - {f}")
        total += len(fails)

    print(f"\n{total} style issue(s).")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
