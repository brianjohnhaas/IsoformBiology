# Two defects in `scripts/merge_blocks.py`, found and fixed 2026-12-18

Fixed before the parallel record passes run, because one of them writes a
tracked file from a scratch directory and the other hides shared anchors that
SCHEMA.md requires both sides of a pair to declare.

Only `scripts/merge_blocks.py` changed. No research file, no chapter and no
other script was touched. Every test ran on copies in a scratch directory,
except the one test whose whole point was to show the repository being written
to; that one is described below and the file it touched was restored
immediately.

---

## Bug 1: a merge on copies rewrote the repository's `references.bib`

### What is actually wrong

`build_bib.py` resolves both its inputs and its output from its own location:

    ROOT = pathlib.Path(__file__).resolve().parent.parent

so it reads `<repo>/research/*.yml` and writes `<repo>/references.bib`
regardless of the working directory and regardless of what was merged.
`merge_blocks.py` ran it unconditionally after every write, by absolute path
next to itself. A merge pointed at copies in `/tmp` therefore wrote a tracked
file in the repository.

This has happened before and was noticed once. `research/reviews/ch02/cases/CASES-REPORT.md`
discloses it in its own repository-state section: "`merge_blocks.py` rebuilds
`references.bib` as a side effect and resolves its own root, so running it from
a scratch directory still **rewrote the repository's `references.bib`**; the
content is unchanged (1229 entries, same md5) but its mtime moved."

Two things make it worse than a stray write. The bibliography that write
produces is derived from the repository's records, so it has nothing to do with
the merge that triggered it: the `wrote references.bib: 1247 entries from 12
research files` line a flat-copy rehearsal prints is a statement about the
repository. (A rehearsal on a *full replica* tree, with its own `scripts/`, was
always safe and its entries line always meant something. Chapter 11's FG pass
did exactly that and said so — it copied the repository tree and re-ran there
"so that no `.merged` marker was left beside the real `FG.yml` and the real
`references.bib` was never rewritten." Its scratch-tree entries line is not an
instance of this defect.) And with several passes running at once, the write
lands on a file another agent may be mid-way through regenerating.

**The brief overstated one thing and it is worth correcting: `--dry-run` does
not reach the rebuild.** The dry-run branch returns at the `(dry run, nothing
written)` line, before the `subprocess.run`. Verified: a dry run from
`/tmp/.../t1-dry` left `references.bib` with the same sha256 and the same
mtime. The run that reaches back into the repository is a *real* merge on
copies, which is exactly what a rehearsal of a block is.

### The failing test

Because the repository's records and `references.bib` are in sync (the
`build_bib` gate passes), regenerating the bibliography reproduces it byte for
byte, so a checksum alone cannot show the write. So the test introduced one
line of divergence first:

    printf '%% SCRATCH-TAMPER-MARKER ...\n' >> references.bib     # repo, tracked
    cd /tmp/.../t2-real
    python3 /repo/scripts/merge_blocks.py ./07-neuro-mendelian.yml ./BLOCK-test-patch.yml

against copies of `research/07-neuro-mendelian.yml` and a one-field patch block,
with the HEAD script. Result:

| | before | after |
|---|---|---|
| sha256 of `references.bib` (first 16) | `b734ec42a2489c6f` | `d3ab9e133451e13f` |
| mtime | 1797639970 | 1797639983 |
| occurrences of the marker line | 1 | 0 |

and `find <repo> -newer <marker> -type f` outside `.git`, `__pycache__` and
`_book` listed exactly one file: `references.bib`. The merge printed `wrote
references.bib: 1247 entries from 12 research files` while the file it had just
merged was a copy under `/tmp`.

`git checkout -- references.bib` was run immediately afterwards.
`git hash-object references.bib` then equalled `git rev-parse HEAD:references.bib`
(`006cc3717b2aa510643a9e95eba4942b3c0cd6ae`).

### The fix, and why this one

The rebuild now happens exactly when the file this merge wrote is one of
`build_bib.py`'s own inputs — that is, when `base_path.resolve().parent` is the
`research/` directory beside the `build_bib.py` that would be run, and the base
file is a `.yml`. Otherwise the merge prints why it is not rebuilding, says what
it did write, and returns 0.

**Residual hazard, not changed by this pass.** A merge still writes a `.merged`
marker beside every block file, before the bibliography step, so a rehearsal
that copies only the base and passes real
`research/reviews/chNN/records/BLOCK-*.yml` paths marks those real blocks and the
next genuine merge of them then refuses. That guard is deliberate and
load-bearing, so it was left alone; the skip message now says plainly that the
merge wrote the base file and a marker beside each block rather than claiming
nothing outside the scratch directory was written. **Copy the blocks as well as
the base.**

The deciding constraint is that a merge against copies must be safe **with no
flag**, because the person doing a rehearsal is precisely the person who does
not know the flag exists. That rules out the other three candidates:

- **An opt-out flag (`--no-bib`).** Leaves the dangerous behaviour as the
  default. A forgotten flag is the bug again, and the hand-rolled argument
  parser in this script would also treat a value-taking flag's value as a block
  path.
- **Making the rebuild explicit / opt-in.** Reintroduces the failure the
  rebuild was added for: `references.bib` went stale seven times on 2026-12-05
  and CI failed on `build_bib.py --check`. It would rely on every future merge
  remembering a flag, and the gates depend on it not being forgotten.
- **Making the output follow the input** (bibliography at `base.parent.parent`).
  For a flat copy of one research file — the usual shape of a rehearsal, and
  the shape of the test above — that writes a `references.bib` one level *above*
  the directory the merge was pointed at. Same class of fault in a new place.
  It would also mean inventing a bibliography for a directory that is not a
  book.

Deriving the condition from `build_bib.py`'s own path rule keeps the two
scripts' notions of "the tree" from drifting apart, and needed no change to
`build_bib.py`.

### Verified afterwards

1. **The repository is left alone.** The same real merge on copies, with the
   fixed script, after appending a second marker line to the real
   `references.bib`: sha256 unchanged (`874a97cb479f24e5` before and after),
   mtime unchanged, marker still present, and the `find -newer` sweep listed no
   repository file at all. The script printed `not rebuilding references.bib:
   ... is not one of .../research/*.yml` and exited 0. The marker line was then
   removed with `git checkout -- references.bib`. The message was re-read after
   its final wording with the block in a sub-directory of its own, which is the
   shape that shows the `.merged` marker it names.
2. **The normal in-repo merge still rebuilds.** A real in-repo merge could not
   be run (it would edit `research/*.yml`), so it was run on two full replicas
   of the tree — `scripts/`, `research/`, `references.bib` — one carrying the
   HEAD script and one the fixed script, both merging a block that adds a record
   under a bibkey that exists nowhere in the book. Both rebuilt the replica's
   bibliography, both gained `fixture2026scratchmergetest`, and the resulting
   `references.bib` and `07-neuro-mendelian.yml` were byte-identical between the
   two replicas. The only difference in stdout was one shared-anchor note
   printed in a different position, which is bug 2's numeric ordering.
3. **Path forms.** The in-tree test resolves both sides. The predicate was
   first checked in isolation — a copy of the two lines, over six path forms:
   `research/07-neuro-mendelian.yml`, `./research/...`,
   `research/../research/...`, the absolute path, the absolute path through the
   `/home/unix/bhaas/GITHUB` symlink (which points at
   `/home/unix/bhaas/projects/GITHUB`), and a copy elsewhere; the first five
   rebuild and the last does not, as does a non-`.yml` file. The symlink case
   was then confirmed end-to-end through the script itself, by merging on a
   replica whose base file was named through a symlink to the replica root: the
   rebuild ran and the replica's bibliography gained the fixture bibkey. This
   matters here because the two working directories in use are the same tree
   under two names, and an unresolved comparison would have silently skipped the
   rebuild in the repository and left the gate to fail later.

---

## Bug 2: equivalent anchors read as different anchors

### What is actually wrong

The shared-anchor report split `evidence.lines` on commas and keyed on the
token text. So `L55-L55` and `L55` were two different anchors, and two records
quoting the same line of the same document declared nothing to each other —
which is the one thing SCHEMA.md requires of both sides of such a pair.

### The failing test

A fixture of twelve record pairs, each pair on its own `doc_id` and each pair
writing one line in two shapes, plus a thirteenth control pair writing the same
string on both sides so that a silent run cannot pass by printing nothing. Run
with the HEAD script and `--dry-run`:

| pair | A | B | HEAD reports it? |
|---|---|---|---|
| DOC-A | `L55-L55` | `L55` | no — the reported bug |
| DOC-B | `L55-55` | `L55` | no |
| DOC-C | `' L55 '` | `L55` | yes — already handled by `.strip()` |
| DOC-D | `L55 - L55` | `L55` | no |
| DOC-E | `L60-L55` | `L55-L60` | no |
| DOC-F | `L41,L57` | `L57,L41` | yes — already handled, each line is its own key |
| DOC-G | `L20-L30,L41` | `L41,L30-L20` | partly — `L41` only, the range not |
| DOC-H | `L50-L60` | `L55` | no |
| DOC-I | `L55–L55` (en dash) | `L55` | no |
| DOC-J | `55` | `L55` | no |
| DOC-K | `L055` | `L55` | no |
| DOC-L | `55` as a YAML int | `L55` | no |
| DOC-CTRL | `L55` | `L55` | yes (control) |

So two of the four extra shapes the brief asked about were already handled and
are not claimed as fixes here: outer whitespace is stripped today, and the order
of a comma list never mattered because the report already keys per line rather
than on the whole string. What was being missed is a degenerate range, a range
written backwards, inner whitespace, a dash that is not a hyphen, a missing `L`,
a leading zero, a non-string value, and a line sitting inside another record's
range.

### The fix

`anchor_lines()` parses each token to integers and emits one key per individual
line: optional `L`, optional leading zeros, optional range in either endpoint
order, hyphen or any of the Unicode dashes, inner whitespace removed. A range is
expanded rather than keyed whole, which is what catches `L55` inside
`L50-L60` — the same defect wearing different clothes. A range wider than 200
lines is keyed whole instead, because the widest range anywhere in the twelve
research files is 15 lines and expanding a four-figure typo would bury the
report. A token the parser does not recognise keys on itself, upper-cased: the
parser never raises, because this report has already taken a whole merge down
once, when it sorted a dict whose keys mixed `int` and `str` doc_ids.

Because a shared ten-line range would otherwise print ten identical notes, the
report now prints one note per shared *span*: consecutive lines carrying the
same set of records are coalesced, so `L27` and `L28` shared by one pair print
as `L27-L28`. A single shared line still prints as `L55`, the format the
existing pass reports quote.

### Verified afterwards

1. **The fixture.** All twelve pairs and the control are now reported, DOC-E as
   one `L55-L60` note rather than six.
2. **Edge inputs do not raise.** `None`, `''`, `L0`, `L0-L2`, `l55`, `L12;L14`,
   a YAML list, `abstract`, `L5-`, `LL55`, `3.5`, `L1-L5000` and `L1,L1` all
   return a key list and none raises.
3. **A record no longer shares an anchor with itself.** A one-record fixture
   whose `lines` field reads `L1,L1`, merged with both scripts: the HEAD script
   prints `shared anchor DOC-SELF L1: SELF-001, SELF-001`, the fixed script
   prints nothing. Run, not reasoned.
4. **Superset over the real book.** Both scripts were run with `--dry-run` on
   scratch copies of all twelve research files with a no-op block, and both
   reports were reduced to the set of record pairs flagged on a shared document,
   with every span expanded to its individual lines:

   | | HEAD | fixed |
   |---|---:|---:|
   | notes printed | 552 | 564 |
   | record pairs flagged on a shared document | 796 | 809 |

   **No pair was lost and no pair lost a shared line.** Of the notes, 17 HEAD
   notes are absent from the new report and 29 notes are new. Fourteen of the 17
   coalesce into 7 range notes over the same records (`L27` + `L28` becoming
   `L27-L28`), and the remaining three are reissued with a further record added
   to the same line: `PMC13161560` L3, and `PMC4062061` L37 and L53. Eight pairs
   that were already being flagged gained an additional shared line, so they are
   more complete rather than new: SCS-141/172, SCS-173/174, SCS-158/159,
   SCS-108/151, SCS-152/153, CAT-131/132, CAT-131/214, CAT-020/121. Thirteen
   pairs are new, below.

### The thirteen pairs the fix surfaces

These are in the committed records now, and the old report was silent on every
one of them. Whether each is a legitimate shared anchor cannot be settled from
here: it turns on whether the quoted spans overlap, and eleven of the thirteen
are a line inside another record's range, where a quote of at most 25 words may
well sit on a different line of that range entirely. What is checked below is
only whether each record's `note` names the other record's id, by substring — a
weaker test than reading the declaration. No record file was edited by this
pass.

| file | doc_id | records | shared | why it was invisible | each note names the other? |
|---|---|---|---|---|---|
| 06-cancer | PMC10681888 | CAN-508 + CAN-523 | L55 | `L55-L55` vs `L55,L57,L59` — the exact defect in the brief | both |
| 06-cancer | PMC11879867 | CAN-506 + CAN-524 | L58 | `L58-L58` vs `L55,L56,L58` | both |
| 08-singlecell-spatial | PMC10691540 | SCS-197 + SCS-206 | L42 | `L42,L47,L93` vs `L42-L44` | **neither** |
| 08-singlecell-spatial | PMC13161560 | SCS-326 + SCS-327 | L3 | `L3-L15` vs `L3,L27,L142,L146,L167` | **one side** (SCS-326 only) |
| 08-singlecell-spatial | PMC13161560 | SCS-326 + SCS-329 | L3 | `L3-L15` vs `L3,L53,L189` | **neither** |
| 09-catalogs | PMC11701607 | CAT-116 + CAT-117 | L84, L87, L89 | `L84-L89` vs `L84,L87,L89` | both |
| 09-catalogs | PMC13689501 | CAT-109 + CAT-129 | L47 | `L47` vs `L47-L48` | **neither** |
| 09-catalogs | PMC4062061 | CAT-112 + CAT-131 | L37 | `L37-L38` vs `L35,L37,L53-L54` | both |
| 09-catalogs | PMC4062061 | CAT-112 + CAT-132 | L37 | `L37-L38` vs `L37,L53,L118,L134` | **neither** |
| 09-catalogs | PMC7778937 | CAT-115 + CAT-179 | L85, L87-L88 | `L85-L88` vs `L85,L87,L88,L119` | both |
| 09-catalogs | PMC9486585 | CAT-023 + CAT-423 | L54 | `L51-L56` vs `L54` | both |
| 09-catalogs | PMC9579139 | CAT-125 + CAT-516 | L43 | `L40,L42-L43` vs `L43` | both |
| 09-catalogs | PMC9825462 | CAT-146 + CAT-180 | L90, L92-L93 | `L90-L93` vs `L90,L92,L93,L129` | both |

So eight of the thirteen were already declared on both records even though no
check could see the overlap, one is declared on one side only, and four are
declared on neither. The four, and the one-sided pair, are what the chapter 6,
8 and 9 record passes should look at: read the two quotes, confirm they do not
overlap, and declare the pair on both records — or split the anchors.

---

## Gates

`bash scripts/gates.sh`, run with this report already in the tree and after the
last edit to the script, verbatim:

```
check_overlap          PASS
check_claim_echo       PASS
build_bib              PASS
check_citations        PASS
check_figures          PASS
check_fig_text         PASS
check_withdrawn        PASS
check_headings         PASS
check_xrefs            PASS
check_style            PASS
check_accounting       PASS

all 11 gates pass
```

## State of the tree

`references.bib` is byte-identical to its committed state.
`git hash-object references.bib` = `006cc3717b2aa510643a9e95eba4942b3c0cd6ae`
= `git rev-parse HEAD:references.bib`, and its sha256 is
`d3ab9e133451e13fc666907b337120e3c17c28122a341984eeff714313055aef`, the value
taken before any test ran.

It was modified twice during this work, both times deliberately and both times
restored with `git checkout -- references.bib` within the same shell command or
the next one:

1. The bug 1 proof. One comment line was appended to it by this pass, and the
   HEAD script, run from a scratch directory, then rewrote the whole file and
   removed that line.
2. The post-fix check. A second comment line was appended by this pass; the
   fixed script left the file alone, as intended, so the line was still there
   afterwards and was removed by the restore.

Disclosure: in both episodes the tracked file sat modified for a few seconds
while other passes were active in this repository. The tree moved under this
work: `HEAD` advanced from `d26bbff` to `24767dd` part-way through, which among
other things carried a five-line change to `research/04-technology-arc.yml` that
is not this pass's, and `chapters/03-plants-fungi-other.qmd` showed as modified
in the working tree for part of that window and no longer does. Nothing of
anyone else's was touched. The scratch copies the bug 2 analysis was computed on
were re-compared against the working tree afterwards: all twelve research files
still match it byte for byte, and those twelve also match `HEAD`, so the thirteen
pairs above are pairs in the committed records as they stand now.
`references.bib` carries the same blob at both commits (`006cc37`), so the
byte-identity claim holds against either.

Mine, and only mine: `scripts/merge_blocks.py` modified, this report added.
Nothing was committed or pushed.
