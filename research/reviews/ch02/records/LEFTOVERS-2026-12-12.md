# The leftovers of REVIEW-2026-12-12, finished

Leftovers pass, 2026-12-12. Block at
`research/reviews/ch02/records/BLOCK-02-leftovers-2026-12-12.yml`.

This pass took the closing list of
`research/reviews/ch02/records/CORRECTIONS-2026-12-12.md` — the sixteen items
that pass deliberately did not reach — plus the two specific questions the
dispatch added, and finished all of them. Nothing in `research/02-animals.yml`,
the chapter or `research/drafts/` was edited; no `git add` and no commit. No
`.merged` marker sits beside the block: the four merges this pass ran were on
copies in its own scratch directory.

Corpus reads in this pass used `paperclip` 0.9.11, read from
`paperclip --version`.

**Every amendment below was written from the cited line, read whole.** Each
document was dumped once with `paperclip cat --full` into this pass's own
scratch directory and read locally through a helper that prints a named line in
full and logs which line it printed; 139 line reads are in that log. The review's
proposed replacement sentences were used as pointers to lines and not as text,
and the shingle check at the end reports what that left.

**Truncation disclosure, corrected.** An earlier draft of this file said four
display calls passed a corpus read through a cap and that none of them
truncated. Both halves were wrong, and the correction is here rather than
quietly dropped. **Seven calls were capped**, and I then measured every line
each one printed against its cap rather than eyeballing it:

| call | lines | cap | truncated? |
|---|---|---|---|
| `head -c 320` per line | `PMC6142364` L50–L67 | 320 | **yes, L67** (357 chars); L50–L66 are 110 chars at most |
| `cut -c1-2000` | `PMC6142364` L34, L38, L84, L88, L93 | 2000 | no (longest 1574) |
| `cut -c1-900` | `bio_06005ced71a3` L10, L11, L12 | 900 | **yes, L11** (962) |
| `cut -c1-1400` | `PMC4941388` L5, L8 | 1400 | **yes, L8** (1465) |
| `cut -c1-900` | `PMC8346542` L8, L41 | 900 | no (longest 477) |
| `cut -c1-2600` | `PMC11923317` L46, L56, L57 | 2600 | no (longest 1018) |
| `cut -c1-700` | `bio_06005ced71a3` L28 | 700 | no (636) |

**The three truncated lines were re-read whole, with the output printed and not
suppressed, and nothing in any of them changes a finding.** `PMC6142364` L67
lost only a reference to the dataset's mean CDS length; `PMC4941388` L8 lost its
closing sentence about the gene's importance; `bio_06005ced71a3` L11 lost a
NovaSeq configuration. All five lines of the 2000-cap call, `PMC6142364` L38
among them, are shorter than the cap, so the floor-of-ten finding that `ANM-038`
rests on was read whole the first time.

**One context-window read, also disclosed.** To check whether the Methods state
the exon floor, I printed ±110 characters around each occurrence of `ten` and
`at least` in `PMC6142364` L98, L102, L106, L107 and L113, which is a truncated
read by another name. The negative finding does not rest on it: it rests on a
regex search over the whole dumped document, printed in full, for `more than
ten`, `more than 10`, `at least ten`, `at least 10`, `> 10`, `ten`, `10`, `all
categories`, `each category` and `every category`. `ten` and `all categories`
each return L38 and nothing else. The three other numeric hits — L105, L111 and
L131 — were then read **whole**, and they are read counts per junction and a
simulated-genome range, not an exon count per species, which is now what
`ANM-038`'s note says.

**One claim sentence changed, and no stored quote was altered anywhere.** Seventeen
entries touch only `note:`, or `note:` with `lines:` and `anchor:`. The
eighteenth, `ANM-090`, also changes two words of its claim, for the reason in
section 3; the word-diff is there, and `merge_blocks.py`'s own
numbers-in-claim report shows no digit lost or gained. A diff of each whole
record against the base file shows `evidence` and `note` as the only differing
top-level keys apart from that one claim, and inside `evidence` only `lines` and
`anchor`.

## Tally

| | count |
|---|---|
| items on the previous pass's not-reached list | **16** (11 note amendments + 5 widenings) |
| of those, finished | **16** |
| further questions the dispatch set | **2** (`ANM-071`, the mitchell bibkey) |
| of those, settled | **2** |
| records amended | **18** |
| of those, `claim:` rewritten | **1** (`ANM-090`, two words, no digit) |
| patches (`id` + `note`) | **13** |
| whole records (`lines:`/`anchor:` change) | **5** |
| records amended beyond the work list | **1** (`ANM-038`) |

Work list, mapped to entries:

| work-list item | records |
|---|---|
| 1. `ANM-047`, the sharpest | `ANM-047` |
| 2. the two urgent re-tierings | `ANM-058`, `ANM-070` |
| 3. the four remaining widenings | `ANM-044`, `ANM-064`, `ANM-088`, `ANM-090` |
| 4. the nine remaining note amendments | `ANM-039`, `ANM-043`, `ANM-046`, `ANM-060`, `ANM-081`, `ANM-083`, `ANM-104`, plus the note halves of `ANM-064` and `ANM-088` |
| the `ANM-071` decision | `ANM-071` |
| the one-bibkey-two-versions ruling | `ANM-086`, `ANM-087`, `ANM-088` |
| not on the list, added | `ANM-038` |

## 1. `ANM-047` — verdict: the claim is right and both its denominators are the header's

**Verified at `PMC4432959` L87 and L92, both read whole, with L84, L85, L95, L96
and L103 read as well.**

`lines:` and `anchor:` widen from `L92` to `L87,L92`. The claim is unchanged.

L92 is the bare row `ExSk | Exon skipping | 513 | 500 | 1.8% | 3.3% | 1.0%`.
L87 is the header, and it names seven columns, of which the claim uses two:

- column five, a share of the study's alternative-splicing events — the claim's
  1.8 per cent;
- column seven, a share of all the transcripts the study detected — the claim's
  1.0 per cent.

So **the claim's two denominators are the header's two, and no third
denominator has crept in.** The column mapping was checked by arithmetic as well
as by reading, because a header label is a label and the review's finding was
about meaning: the table's seven event counts sum to 27,999 and 513 of those is
1.8 per cent, confirming column five; 500 transcripts is 1.0 per cent of about
48,000, and the four largest rows' column-seven percentages each imply a
detected total between 47,700 and 48,100, confirming column seven. Column six,
3.3 per cent, implies a denominator of about 15,140 alternatively spliced
transcripts, and 15,140 of 48,000 is 31.5 per cent, which is exactly the "less
than 32 per cent" L84 states and `ANM-046` carries. The three columns are
therefore three different denominators of one row, the claim takes two of them,
and the arithmetic of the whole table closes.

**The arithmetic above is this project's and is filed as such.** 27,999, about
48,000 and about 15,100 are on no line of the paper, so the note labels all
three SCHEMA kind 3, says not one of them is citable, and says not one of them
is in the claim. They are there to identify the columns, which is a different
job from being figures the book may state.

Two further things the note now records that the review did not ask for:

- **The header says "all transcripts" without saying all of what.** The scope is
  the body's, at L84, which has the transcripts detected in this study — and that
  is the wording the claim already carries, so the claim is right and the note
  now says where the scope comes from.
- **Why column six is left out**, and the `+` marker on it, explained at L96 as
  transcripts carrying more than one kind of event, which is why that column
  does not sum to 100. A later pass that reads the row and wonders where 3.3 per
  cent went now has an answer and will not add it.

The note's closing sentence said "the line it cites"; it now says "the lines it
cites", since there are two.

Everything else the note asserted checks out at the lines: Table 3 is a data
table and not a figure legend; the body corroborates only qualitatively at L103;
the three-transcript floor is the header's asterisk, explained at L95 and stated
in the body at L83; the abstract at L8 does call exon skipping the least common
mode while rows L93 and L94 both sit at 0.5 per cent of events.

## 2. The two re-tierings

Both records filed this project's own judgement as a SCHEMA kind 1 missing fact,
which is promotable, so a promotion pass reading either would have gone looking
for a line that does not exist. Both are now kind 3, both say in the note which
half is the line's and which is the project's, and both say in so many words
that a promotion pass should not go looking.

### `ANM-058` — the repertoire, and why the finding landed here first

**Verified at `PMC7668243` L6 and L48, read whole.**

L6 states the repertoire of fifteen spliced leaders, and states the method: a
systematic comparison of the genomic setting of the trans-splicing events of
each leader, from which the SL2-type subset was picked out. That is the kind 1
half and it stays kind 1.

What L6 does not state, and no line read here states, is that the size of the
repertoire is what made the comparison possible, or that it is the reason
SL2-type leaders were reported in this species before any other outside the
Rhabditina. Both are inferences from the method. They are now a single kind 3
clause, marked as re-tiered on 2026-12-12 and as not promotable.

**Where I went further than the review.** The review kept "is what made the
comparison possible there" as kind 1 and moved only the "found here first"
clause to kind 3. That split does not hold at the line: L6 says what the method
compared, not that the repertoire is what enabled it. Enablement is a step the
reader supplies. Both clauses are kind 3 here, and the note says so. The rest of
the note is unchanged and confirmed: stem-loop 3 is named at L48, and the
bylines of `ANM-056`/`ANM-057` and this record share no name string.

### `ANM-070` — what a signature of binding was, in an abstract-only record

**Verified at `83896466` L1, the whole of this record's access, read whole.**

L1 says that the widely conserved alternative exons carried signatures of
binding by five named factor families, and that this implicates them as
ancestral mammalian splicing regulators. It does not say what a signature of
binding is. The note's reading — that it means a motif enrichment rather than a
binding measurement — is very likely right about the underlying paper and is not
readable here, which is exactly what `text_access: abstract_only` exists to
prevent. It is now kind 3, and the note bars a chapter sentence from saying
which.

**Two things beyond the review.**

- The `tier:` sentence itself said "sequence-signature analysis", which is the
  same unanchored reading one field up. It now says a signature analysis, and
  says that what was measured to produce a signature cannot be read here.
- The note's "the abstract gives no count of conserved exons" was too broad in
  one direction and too narrow in another. L1 gives no number for the widely
  conserved exons, which is the set in this claim; but it does carry an
  unquantified "thousands" over a pooled set of exons newly found here, exons
  confined to one lineage, and conserved ones. The note now scopes the absence to
  this claim's set and names the pooled magnitude, so nobody reads the note as
  saying the abstract is silent about quantity.

## 3. The four remaining widenings

Each is a whole-record entry, because `merge_blocks.py` reads an `evidence` key
as a replacement. **Six lines are newly cited across the four records**, more
than the review proposed, and every one was first checked against every record in
every `research/*.yml` file in the book, not just chapter 2's: all six are free,
so none of these widenings creates a shared anchor and none needs a reciprocal
declaration. Two of the four turned out to need more than a widening — `ANM-044`
needed a second line and a caveat, and `ANM-090` needed its claim amended — and
in both cases it was the act of opening the line that showed it.

### `ANM-044` — `L43,L47,L74` to `L34,L43,L47,L48,L74`

**Verified at `PMC6142364` L34 and L48, read whole, with L22, L39, L43, L47 and
L74 read as well.**

L48 carries the three exception species and the short-intron finding, which was
the review's point and is correct. Two things the review did not see, both now in
the note:

- **The note said the three are "named at L48 as Ectocarpus siliculosus,
  Klebsormidium netis and Bigelowiella natans". L48 does not print two of those
  binomials.** It has "the multicellular phaeophyte E. siliculosus", "the
  charophyte Klebsormidium netis" and "B. natans". The full form of the first is
  at L39; of the third, at L22. The note now says what L48 actually gives.
- **One of the claim's three clade labels was on no line this record cited, and
  now it is.** L48 labels the phaeophyte and the charophyte; it gives `B. natans`
  with no group at all. "Chlorarachniophyte" is at L22 and at L34, and **L34 is
  now cited**, which closes the gap properly instead of only naming it in the
  note. L22 would not have worked: `ANM-045` anchors a different finding there,
  so widening into L22 would create a shared-anchor pair needing a reciprocal
  declaration on `ANM-045`, a record outside this work list. L34 carries the same
  clade label and, checked against every record in every `research/*.yml` file in
  the book, is free.
- **And L34 brings a caveat a writer needs.** Those authors report on that line
  that their own exon-skipping frequencies for *B. natans* came out significantly
  lower than the figure its genome paper gave, from two later transcriptome
  datasets, and that they cannot account for the difference. So one of this
  claim's three exception species is one whose skipping frequency the same paper
  holds to be unsettled. The note says that and says no chapter sentence should
  lean on that species alone. None of this was in the review.
- "Brown alga" in the claim is this book's rendering of the line's "phaeophyte".
  The note now says so rather than leaving it to look like the line's word.

### `ANM-064` — `L9` to `L9,L13`

**Verified at `bio_06005ced71a3` L9, L13 and L24, read whole, with L10, L11,
L12 and L28 read as well.**

The claim says the species set is "made up mostly of non-model species". L9, the
only line cited before, says the set includes two named model organisms "as well
as numerous non-model species". Numerous is not most. The majority statement is
L13's: the majority of the dataset's species are non-model organisms, which L13
then describes as undersampled and poorly characterised at genome and
transcriptome level. L13 is now cited and the note says the claim's "mostly"
rests on it and not on L9.

The note's uniqueness assertion is repaired. L24 calls *C. elegans* "a model
species included in our dataset" for which a curated genome assembly and
structural annotation are available. It does not say it is the only species of
the set with one, and L9 names a second model organism, *Schmidtea mediterranea*.
The note now states what L24 states and bars a chapter sentence from making the
nematode unique in that respect.

The rest of the note holds and is unchanged: the seven phyla are named only in
the Figure 1 caption at L10, which is why this record does not name them — good
practice and SCHEMA's own rule; the paired sequencing is at L11 and L12;
`ANM-065` shares L9 and quotes L28, which I opened to confirm.

### `ANM-088` — `L197,L198,L199` to `L193,L194,L197,L198,L199`

**Verified at `bio_63ab51657247` L193, L194, L196–L200, read whole, plus both
`meta.json` files and two searches of `PMC11923317`.**

L194 is the column header and the rows under it are bare numbers without it. It
names the columns in order as injected larvae, dead, surviving adults, per cent
mortality, adult males, adult females, and penetrance of the phenotype in
females. **Every figure in the claim was re-counted from the rows against that
header rather than carried from any report:** L199 gives Dg-sxl as 21 injected,
5 dead, 16 surviving, 9 males, 7 females; L198 gives Dg-tra2 as 41 injected, 38
dead, 3 surviving. All correct.

Two things the note now adds. **L197 is the transformer row and nothing in this
claim rests on it** — it is cited for the table, which the note now says, so a
later reviewer does not read it as an unaccounted-for anchor. And the
`ALLOCATION.md` sentence is repaired; see section 6.

### `ANM-090` — `L40` to `L13,L27,L40`, and a claim repaired

**Verified at `PMC8346542` L13, L19, L24–L32, L38 and L40, read whole, with L3,
L8 and L41 read as well.**

"The three termite genomes available" is L13's — and widening to L13 is what
showed that the claim over-read it. L13 says the orthologues were on a single
exon in, quoting the line, "three termites for which genome information is
available". **Table 1, at L25 to L31, lists a genome for five of the seven
termites surveyed** — the rows for *Reticulitermes speratus*, *Macrotermes
natalensis*, *Cryptotermes secundus*, *Coptotermes formosanus* and *Zootermopsis
nevadensis* — with transcriptome data only for the other two. So L13's three are
three **of** the genome-bearing termites, and the claim's "the three termite
genomes available" asserted that only three termite genomes existed, which this
paper's own table contradicts.

**So this record's claim is amended, and it is the only claim this block
touches.** Word-diff against the base, the whole of it:

```
- recovered from the three termite genomes available
+ recovered from three of the termite genomes available
```

One word in, nothing else moved, no digit changed — `merge_blocks.py`'s
numbers-in-claim report is silent for this record. I amended rather than noting
it because a qualifier that lives only in a note does not reach the writer: the
digest shows claims before notes, and `AGENT-BRIEFS.md` is explicit that a
correction pass which supersedes a figure amends the record that carries it.

**The misprint, now established by opening lines rather than by counting grep
output.** The note said the four single-exon transcripts "come from three
species", which is a count on neither line: L40 writes them as `Rspe_dsx`,
`Mnat_dsx`, `Csex_dsx1` and `Csec_dsx2`, four prefixes. I listed every
dsx-clade gene label in the document — the prefixes are `Cfor`, `Cpun`, `Csec`,
`Hsjo`, `Mnat`, `Ntak` and `Rspe`, one for each species in the survey — and
`Csex` occurs once in the whole paper, on that line. **Table 1 at L27 settles
it**: it gives *Cryptotermes secundus* two dsx-clade genes and names them
`Csec_dsx1` and `Csec_dsx2` with their accessions. L27 is now cited for that, and
it is free book-wide. The note says `Csex_dsx1` *reads as* `Csec_dsx1` rather
than asserting a misprint as a fact, files the three-species reading as kind 3,
and says a reader counting prefixes on L40 alone would get four species.

`ANM-089` also cites L40 and already declares the pair; that declaration still
holds, and L13 and L27 are free. The note's old boilerplate "rather than carried
from the abstract" is gone, since the abstract is now a cited line.

## 4. The nine remaining note amendments

### `ANM-039` — which of two sponges

**Verified at `PMC6142364` L37 and `PMC4432959` L84, L92, L103, read whole.**

The claim covers two sponges; the note said "this same sponge species" without
saying which. L37 names *Amphimedon queenslandica* (43.2 per cent to 73.1 per
cent, p = 2.55e-3) and *Sycon ciliatum* (p = 0.022). `PMC4432959`, behind
`ANM-046` to `ANM-048`, is a study of *A. queenslandica* alone. The note now
names it, says those three records come from a different group, and says the
*Sycon* side of this claim has no counterpart among them — which is the part the
old wording silently dropped.

### `ANM-043` — settled: 24, because 22 is a legend's

**Verified at `PMC6142364` L77 and L78, read whole, with L50–L67, L84, L88 and
L93 read as well.**

**Verified at `PMC6142364` L77, L78 and L130, read whole, with L50–L67, L84, L88,
L93 and L129–L134 read as well.**

Both numbers are real, and the first draft of this amendment settled them on
weaker grounds than the paper gives. L77, in the Results, says the model used
data from a selection of 24 eukaryotes, with AU-ROC 0.752 and a 95 per cent
interval of 0.743 to 0.762. L78, the Fig. 7 legend, describes a model with the
same area under the curve and the same 0.522 probability threshold — so the same
model — as derived from 11 architectural features, 22 species and 18,678
skipping events.

**And then there is the Methods, which the review did not cite and I had not
opened when I first wrote this note.** L130 gives the same selection in full:
18,678 skipping events of known gene architecture from **24** representative
eukaryotic species, split two thirds to one third into 12,452 events for fitting
and 6,226 for testing. So 24 is stated twice in the body, in the Results and in
the Methods, over the very dataset the legend attributes to 22.

**Settled: the count is 24.** This is firmer than a preference between two
numbers. 24 has two body anchors, L77 and L130; SCHEMA bars a caption from being
the sole anchor for a fact and 22 stands only in the Fig. 7 legend; and the two
descriptions are of one model over one dataset, so there is no reading on which
22 is a different, smaller selection.

**The kind 2 rule was also unobeyable as first written** — "must not present it
as a count the paper settles" asks a writer to hedge a figure without telling
them how. It now reads as something a writer can do: a chapter sentence that
gives the training set a size gives 24, anchored at L77 or L130, and never 22.

The remaining facts in the note were checked and stand: the projection is at L88,
the ancestral densities come from the two earlier papers Table 1 credits at
L50–L66 (Csűrös et al. 2011 and Grau-Bové et al. 2017, the second of which is
credited to this paper's own first author, which is why the kind 3 independence
sentence is right), and the ancestral lengths are L67's.

**On "one entry still calls a legend-only figure promotable".** The dispatch
attached that to `ANM-043`; the review entry that says it is remark R2, and its
subject is `ANM-038`, not `ANM-043`. See section 7.

### `ANM-046` — what the abstract does not give

**Verified at `PMC4432959` L8, L83, L84, L95 read whole, with L85, L87–L96 and
L103.**

The note said the abstract "states the same result over alternatively spliced
genes at L8, which is a different denominator". L8 carries no percentage for it
at all. What L8 states over genes is that intron retention is the mode most of
this sponge's alternatively spliced genes undergo — the unquantified counterpart
of the claim's 57.1 per cent, not a second value for it. The note now says that
and bars a chapter sentence from presenting the two as one measurement.

**Also repaired, which the review did not flag: the mirror of `ANM-039`'s
defect, on this side of the pair.** The note said "the same species is
Grau-Bove's sponge in ANM-039", where `ANM-039` covers two sponges. It now says
this species is the *Amphimedon* of that pair and that the other sponge there has
no counterpart in this paper. Both sides of the declaration now say the same
thing, which is what SCHEMA asks for and the reason it asks.

The rest of the note holds: the three-transcript floor is at L83 and restated in
the Table 3 footnote at L95.

### `ANM-060` — the attribution's own line

**Verified at `PMC7668243` L38, L51 and L77, read whole.**

The note's statement is true and its anchor appeared nowhere in the record. L51
gives about 4 per cent and 15 per cent with no reference marker on either. L77,
in the Methods, attributes the 15 per cent — together with a companion figure
putting 38 per cent of *C. elegans* germline-expressed genes in operons — to
Reinke and Cutter 2009. The note now names L77 and adds the rule that follows: a
chapter sentence using this contrast must not credit the *C. elegans* side to
this paper.

**Where I declined the review's suggestion.** It proposed "consider widening
`lines:` to `L51,L77`". I did not. Every figure in the claim is on L51, so a
reader following the anchor can check the claim; the attribution is a fact about
the record, and the established remedy for that in this file is to name the line
inside the note. Widening would also turn a patch into a whole-record entry for
no claim-level gain. The note says in so many words why L77 is named rather than
cited, so the next reader does not reopen it.

The rest of the note is good and unchanged: L38's "Although likely incomplete"
and its five-to-15 operons per data set are adjacent statements and not one
cause, and L51's own poor synteny finding is on the same line as the figures.

### `ANM-081` — four citation markers, not four species

**Verified at `PMC4941388` L49, read whole, with L5, L8, L3 and L116.**

L49 says Dsx isoforms are well conserved within the coleopteran lineage, with
four reference markers, and then proposes a shared set that may indicate common
ancestry. **There is no species count anywhere on the line**; I re-counted the
markers from the line and there are four. Four citations are not four species,
and this paper's own species would be added to those reports rather than be one
of them. The note now says that, and adds that a generalising chapter sentence
must keep the authors' own hedge, which L49 states as a set that *may* indicate
common ancestry.

**I then opened all four references rather than describing them from the
markers**, which an earlier draft of the note did: they are at L102, L103, L104
and L116, and each is a report on beetles other than this paper's. One further
thing fell out of opening them, and it is not in the review: **reference 7, at
L104, is first-authored by a name string that also stands on this paper's own
byline at L3**, so the four reports are not four independent groups either. The
note says so, which strengthens the independence disclosure already on this
record rather than duplicating it.

The independence declaration on this record was confirmed at the lines rather
than taken on trust: the NIBB division is at `PMC4941388` L5 and at
`PMC8346542` L8, and the two shared byline strings, Hiroki Gotoh and Teruyuki
Niimi, are on `PMC4941388` L3 and `PMC8346542` L3.

### `ANM-083` — a focus, not an exclusivity

**Verified at `PMC4941388` L54 and L116, read whole.**

L54 says all functional studies of dsx in weaponed coleopteran species "have
focused on" postembryonic development, especially the prepupal period. A focus
is not an exclusion, and the stated scope is postembryonic development with the
prepupal period singled out inside it. The note had turned that into "the only
window every functional dsx study in weaponed beetles has examined", which is an
unscoped absence about a literature. It now reports the concentration of effort,
names the wider postembryonic scope, and bars two readings rather than one: the
isoform having no function, and an absence of work elsewhere.

Two additions from the line. L54 hedges on its own account, putting it as the
short female isoform looking to have no role in the weapon traits when it is
knocked down over the prepupal period, and it names gonad development and the
embryonic stage as what is left to test — so the record now carries the authors'
hedge instead of only the project's rule. And the kind 1 half is anchored
properly: the ovarian result is in *Tribolium castaneum*, cited there as
reference 19, which this paper's reference list at L116 gives as Shukla and
Palli, a byline sharing no name string with L3's.

### `ANM-104` — three records, two bylines

**Verified at `PMC3496713` L3, L87 and L119, `PMC5259850` L3, and
`PMC10745283` L1–L3, read whole.**

`ANM-102` and `ANM-103` both cite `PMC5259850`, so there are two bylines behind
the three records and not three. Both bylines were read and the ordinal
re-counted from them: `PMC3496713` L3 is Low, Chen, Yildirim, Edery, and
`PMC5259850` L3 is Cao, Edery, so Edery is last on each; `PMC10745283` L3 names
him as its sole author. The note now says two bylines, names them, and keeps its
conclusion, which is right: the whole thermosensitive-intron case in this chapter
rests on one laboratory.

**A defect of my own, found and fixed before hand-back — and my first fix for it
was also wrong.** The replacement is spliced into the base note at a comma, and
its first version ended in "So" where the base's next word was "so", giving
"PMC10745283 L3. So so the whole thermosensitive-intron case". No gate in this
project looks for a doubled word; I found it by adding a doubled-word pattern to
the join scan. The fix changed "L3. So" to "L3, so", which left "L3, so so" —
still doubled, because the duplicated word was the base's and not mine. The
second fix ends the replacement at the comma and lets the base's own "so"
continue. **I only caught the second one by re-reading the generated note rather
than trusting the edit**, and then re-running the scan, which now reports zero
doubled words and zero join defects across all eighteen notes, the block header
and the one amended claim. The lesson is small and exact: when a replacement is
spliced into surviving text, read the join in the output, not in the patch.

One other part of this note was confirmed while the line was open, because the
cited line and the claim were in front of me at once: L87 attributes the
splice-site-strengthening result to reference 3, and the reference list at L119
resolves it to Low, Lim, Ko and Edery 2008, so "these authors' earlier work" is
correct. The claim itself is accurate against L87 and carries no run of its
wording.

### The note halves of `ANM-064` and `ANM-088`

In sections 3 and 6.

## 5. `ANM-071` — the six-word run, and why both repairs were refused

**Verified at `PMC6142364` L68 and L32, read whole. The claim is not changed.**

L68's exclusion list reads "but not in most other animals, unicellular
holozoans, fungi, or other protists that also exhibit high IR frequencies". The
claim renders it "most other animals, unicellular holozoans, fungi, and the
other protists that also retain introns often". The shared run is the six words
from *most* to *fungi*; the claim diverges at the next word.

**Nothing mechanical in this repository can see it**, and the note now says why:
`check_claim_echo.py` reports at eight words, and at six it compares a claim only
against stored quotes, of which this record's is the separate
intron-length-and-density span of the same line. **No stored quote anywhere in
the book holds this run, which I ran rather than asserted**: every field this
pass wrote and every claim in the block were shingled at six words against the
stored quotes of all twelve `research/*.yml` files, and the result is zero hits.
A separate run shingled each block claim against its own cited lines and found
this run and one other, `ANM-070`'s regulator-family names. So this note is the
only record of it, which is the point of writing it down.

**The decision, now in the note.** Two repairs were available and both were
refused by the previous pass, and this pass agrees with both refusals and has
recorded the reasons rather than re-litigating them:

- **Reordering the list** would break the run while changing nothing the claim
  says. Worse than cosmetic: the parse question is where *most* stands in
  relation to the rest of the list, so reordering would destroy the one thing the
  claim exists to preserve.
- **Resolving the list**, by inserting a word that fixes what *most* governs,
  would put this project's parse in those authors' voice and leave the claim
  impossible to check against its own line.

So the claim carries the list in the order L68 prints it, attributed to those
authors, and the run stays. On the SCHEMA kinds the note files this as a fact
about the record's own wording rather than about the biology — checkable by
reading the claim beside L68 — and says explicitly that it is **not** promotable,
because no line of any paper states it. That last clause is there on purpose: it
is the same trap that produced the `ANM-058` and `ANM-070` misfilings, and a
disclosure labelled kind 1 without it would send the next promotion pass hunting.

## 6. `mitchell2025dungbeetlesexcascade` — one bibkey, two versions

**Verified at both `meta.json` files and at the lines, on 2026-12-12.**

| record | document | `preprint:` | its document's own DOI | verdict |
|---|---|---|---|---|
| `ANM-086` | `PMC11923317`, `source: pmc`, journal Evolution & Development | absent | `10.1111/ede.70004` | flag correct for its lines |
| `ANM-087` | `PMC11923317`, same | absent | `10.1111/ede.70004` | flag correct for its lines |
| `ANM-088` | `bio_63ab51657247`, `source: biorxiv` | `true` | `10.1101/2024.10.10.617608` | flag correct for its lines |

**Each flag matches the lines its own record was read from, so this is not a flag
error**, and the version split is real rather than a metadata artefact: `Dg-tra1`
occurs four times in the preprint and zero times in the published text, and
searches of the published text for the sample-size table's column heading and
for the word *penetrance* both return nothing, so the table behind `ANM-088` is
reachable only in the preprint. That is why `ANM-088` exists.

**The ruling is now on all three records**, so a writer meets it wherever they
enter: by the standing ruling in `research/AGENT-BRIEFS.md`, where the records on
one bibkey disagree about publication status, **no chapter sentence gives the
work a publication adjective.** Each record's copy of the passage names the two
documents and the two DOIs as kind 1 facts from the `meta.json` files, files the
ruling itself as kind 2 and not promotable, says which version *that* record was
read from, and says the real repair is in the bibliography and is owed before
publication. The three copies are not one shared fragment: each states its own
side, which is the mistake the briefs warn about.

**`ANM-088`'s `ALLOCATION.md` sentence.** The note claimed the arrangement is
one `research/ALLOCATION.md` *records*. The arrangement is one that file
describes and SCHEMA sanctions; what is not true is that the case is registered.
I searched the file: it contains no occurrence of `mitchell`, of `ede.70004`, of
`63ab51657247` or of `dungbeetle`, and the bibkey is absent from its generated
list of 58 preprint-read sources. The note now says the file *describes* the
arrangement, says that as of 2026-12-12 the generated list does not contain this
bibkey, cites the file's own statements that a script produces the list rather
than anyone keeping it by hand (its line 214) and that whoever adds a
preprint-read record re-runs that script (its lines 246 to 248), and carries a
date, because running the script will change the answer. **The date is
deliberate**: an undated "`ALLOCATION.md` does not list this" is a statement a
single generator run falsifies, which is the defect `ANM-075` was corrected for.

**One ordinal corrected against the review.** The review cites the re-run
instruction at `ALLOCATION.md` line 247. It spans lines 246 to 248, and 247 is
its middle. The note gives the range.

## 7. One record amended that was not on the list: `ANM-038`

**Verified at `PMC6142364` L37 and L38, read whole, plus a document-wide
search.**

The dispatch asked me to settle the 24-against-22 question and to "record that a
legend is barred as a sole anchor". The review entry that actually raises the
legend-promotability problem is remark R2, and its subject is `ANM-038`:
that note labels its caveats SCHEMA kind 1, and one of them — the floor that
selects the 23 animal species — exists in this paper only in the Fig. 3 legend at
L38. Kind 1 means promotable, and that one is not.

So `ANM-038` gets a one-passage append, and the kind 1 label is qualified
rather than removed. The note now says the exception explicitly: L38 is a figure
legend, SCHEMA bars a legend from being the sole anchor for a fact, a search of
the whole document on 2026-12-12 found the threshold stated on L38 and in no
other line, so the floor cannot be promoted however much it reads like a missing
fact. A chapter sentence may give 23 as the denominator and may say it is not
every animal in the survey; it may not state the threshold as something the
paper reports.

**The negative is now stated as the searches that support it, not as a
conclusion.** An earlier draft said there was "no equivalent in the Results or
the Methods", which is a claim about two whole sections. The note now gives the
searches: the word *ten* and the phrases *all categories*, *each category* and
*every category* each return L38 alone, and every occurrence of the numeral 10
in the document was inspected and is a skipping or retention rate, a read count,
a sequencing depth, an address or a citation. The Methods do set numeric
cut-offs — L105 and L111, both read whole — but those are read counts per
junction that classify an exon or an intron, not exon counts that admit a
species; L131 is a range over simulated genomes. Naming them stops the next
reader re-deriving it, and keeps the note from asserting more than it checked.

**And `ANM-089` is not a second instance**, which I checked rather than
assumed. Its note leaves the gonad tissue to the Fig. 3 legend at L41 and says
the chapter should not state the tissue from that record — a legend refused, not
a legend promoted. Remark R10 of the review marks it `ok` for exactly that
reason. So `ANM-038` is the only record in range that promotes a legend-only
fact, and it is handled.

I also made the threshold exact. L38 has "more than ten exons in all
categories"; the note had "a floor of ten in each category". It now says the
exon counts reached eleven or more in each category compared, which is the same
threshold stated without the ambiguity of "a floor of ten".

This is one record and one append beyond the work list. I took it because it is
the instance the dispatch's sentence points at, it is finishable in one sitting,
and leaving it would mean the legend bar is recorded on `ANM-043`, where the
legend figure is correctly refused, and not on the record that actually promotes
one.

## 8. Where I disagreed with the review

1. **`ANM-058`.** The review split the note's sentence and kept "is what made
   the comparison possible there" as kind 1. L6 does not state enablement, only
   what the method compared. Both halves are kind 3 here.
2. **`ANM-070`.** The review left the note's "gives no count of conserved
   exons" alone as right. It is over-broad: L1 carries an unquantified thousands
   over a pooled set. The note now scopes the absence rather than asserting
   silence. The review also left the `tier:` sentence untouched, and it carried
   the same unanchored reading the amendment was about.
3. **`ANM-044`.** The review's table says only that the three exception species
   are at L48. Two of the three binomials are not printed there, and one of the
   claim's three clade labels is on neither L48 nor any other line this record
   cites. I widened to L48 as proposed and named L22, L34 and L39 in the note
   rather than widening into `ANM-045`'s anchor; the reason is in section 3.
4. **`ANM-060`.** I declined the optional widening to `L51,L77` and said in the
   note why L77 is named rather than cited.
5. **`ANM-090`.** The review's table says only that "the three termite genomes
   available" is at L13. The deeper problem is that "three species" is a count on
   neither line and L40's own prefixes give four, one of them a misprint. The
   note now carries that as kind 3 with its evidence.
6. **`ANM-039` and `ANM-046`.** The review flagged the ambiguity on `ANM-039`
   only. The mirror of it sits on `ANM-046`, which calls this species "the same
   species" as a record covering two. Both sides are fixed.
7. **The review's proposed wording, everywhere.** None of it was used as text.
   Where the shingle check showed my sentence tracking a proposal, I rewrote
   mine; see section 9.
8. **`ALLOCATION.md` line 247** is the middle of a three-line instruction, 246
   to 248.
9. **`ANM-043` again, and this is the largest departure.** The review settled
   the 24-against-22 question on the ground that 22 is a legend's. True, but the
   Methods at L130 state 24 as well, over the same 18,678 events, and the review
   does not cite L130 at all. The count has two body anchors against one legend,
   which makes the settle much firmer, and the kind 2 rule the review proposed —
   give no species count — is replaced by one a writer can obey.
10. **`ANM-044`, in the end further than the review and than my own first
   draft.** L34 is cited rather than merely named, and the caveat L34 carries
   about this species' skipping frequency is now in the record.
11. **`ANM-081`.** The review stopped at "four citation markers are not four
    species". Opening the four references adds that one of them shares a byline
    name string with this paper.
12. **`ANM-090`, the largest finding of the pass and not in the review at all.**
    The review asked for a `lines:` widening. Widening is what exposed a
    claim-level error: Table 1 lists five termite genomes, so "the three termite
    genomes available" was never L13's meaning. The claim is amended.
13. **The dispatch, not the review.** The dispatch attributes the legend-only
    promotability finding to `ANM-043`. It belongs to `ANM-038`, by the review's
    own remark R2; both are handled, and `ANM-089`, the other candidate, was
    checked and is clean.

## 8a. Six errors of my own, and how each was caught

Stated here because a corrections pass that reports only the review's errors is
reporting half of what happened. None of these reached the deliverable.

1. **A doubled word**, `ANM-104`'s "So so" — caught by adding a doubled-word
   pattern to the join scan. No gate in this project looks for one. **My first fix
   for it was also wrong** and produced a second doubled "so"; that one was caught
   by reading the generated note instead of the patch.
2. **A collision-surface count of nine** where the measured answer is fifteen —
   caught by running `merge_blocks.py`'s own subsumption rule instead of counting
   from memory. The block header carried the same wrong number.
3. **A truncation disclosure that named four capped calls and claimed none
   truncated**, where there were seven and three truncated — caught by measuring
   every printed line's length against its cap. The three were re-read whole.
4. **`ANM-043` settled on the weaker of two available grounds**, because I had
   not opened the classifier Methods — caught by searching the dump for the
   training set instead of trusting the two lines the review named.
5. **`ANM-047`'s arithmetic filed as a kind 1 fact**, where 27,999, 48,000 and
   15,100 are on no line and are this project's own — caught by asking which of
   the figures in my own note a reader could check against a line.
6. **A five-binomial species list on `ANM-090`** that reproduced the order of
   `PMC8346542` L19, a line I had not read — caught by the six-word shingle, and
   fixed by reordering, which is legitimate here because nothing turns on the
   order.

Two of the six — the first and the sixth — were found only because a mechanical
check was added or re-run after the text was written. The other four were found
by re-reading my own output against the lines, which is the check this project
has no tool for.

## 9. Checks run

All gate output was written to files and read, never piped into `tail` or `head`.

**Mechanical gates, on a merged copy in this pass's scratch directory, never on
`research/02-animals.yml`.** Which version each gate saw, stated exactly, because
the block was rebuilt several times: `merge_blocks.py`, `check_review_leak.py`
and `check_claim_echo.py` were run on the **final** block. `verify_claims.py` and
`check_claim_digits.py` were run on a copy whose `source`, `evidence`, `quote`,
`lines`, `anchor` and `claim` fields are byte-identical to the final block and
which differs from it in one `note:` field only, `ANM-104`'s — a field neither of
those two gates reads. The difference was established field by field with a diff
rather than assumed, and it is `ANM-104`'s note because that note took one last
correction after those two gates had been started.

- `merge_blocks.py` — 18 replaced, 0 added, 213 claims, **0 problems**, dump
  width 105 with a zero-line round-trip. It reports `ANM-090` as
  `fields=claim,evidence,note` and prints no numbers-lost or numbers-gained line
  for it, which is the mechanical confirmation that the claim edit moved no
  digit. The shared-anchor report lists 27 pairs and **every one of them is
  pre-existing**: not one of the six lines this block newly cites appears in
  it.
- `verify_claims.py research/02-animals.yml` — 213 claims, **0 problems**. Every
  stored quote is still a byte-exact substring of its cited lines, including the
  five whose ranges widened.
- `check_claim_echo.py research/02-animals.yml` — **0** claims reusing a stored
  quote at 8 words.
- `check_claim_digits.py research/02-animals.yml` — 115 claims with a number
  checked, 6 carrying a figure off its cited lines: `DSC-023`, `CEL-005`,
  `CEL-028`, `SWI-018`, `SWI-028`, `SWI-036`. **None is in chapter 2**, and these
  are the same six the review reported, so nothing this block did added one or
  removed one. Run three times, the second and third on merges
  carrying `ANM-090`'s amended claim and its `L13,L27,L40`, with the same six
  flags and the same absence of any chapter 2 record each time.
- `check_review_leak.py` in strict mode, against the whole review directory with
  `--base research/02-animals.yml`, which subtracts each record's own
  pre-correction wording. First run, before this hand-back had been written to
  that directory: **8 fields sharing a span at 8 words**, out of 24,218 spans in
  the haystack. I read all eight. Six were SCHEMA boilerplate
  ("SCHEMA note kind 3, this project's reading", four times), a figure with a
  standard statistical term (`ANM-043`'s 95 per cent interval), and a span
  crossing an edit boundary where both halves are base text (`ANM-046`). **Two
  were real and I rewrote both**: `ANM-088`'s "which is the arrangement
  research/ALLOCATION.md describes", where *describes* came from the review's
  proposed sentence rather than from the file, and the shared mitchell passage's
  "the sample-size table behind ANM-088 is", which tracked the review's analysis.
  Neither was a source's words, but both were a reviewer's.

  **And the first run's haystack was wrong**, which is worth naming because it is
  the mistake the briefs single out: pointed at the whole review directory, the
  gate reads *this hand-back*, which quotes every note in the block verbatim. The
  first run escaped it only on timing; the next run, with this file in place,
  reported seventeen fields with dozens of spans each — every record matching its
  own write-up, and a haystack scoped to the wrong thing. The final run uses a haystack holding only
  `REVIEW-2026-12-12.md` and `CORRECTIONS-2026-12-12.md`, which is what the gate
  was built to compare against. **Final run: 5 fields, down from 8.** The two I
  rewrote are gone, and the five that remain are `ANM-043`'s 95-per-cent-interval
  figure, `ANM-046`'s span across an edit boundary where both halves are base
  text, and the SCHEMA boilerplate "SCHEMA note kind 3, this project's reading"
  on `ANM-058`, `ANM-070` and `ANM-090`. I read all five. None is a source's
  words and none is a reviewer's analysis.

**Checks no gate performs, run by hand:**

- **Whole-record diff against the base.** For each of the five whole records,
  the only differing top-level keys are `evidence` and `note`, plus `claim` on
  `ANM-090`, and inside `evidence` only `lines` and `anchor`. `quote` is
  byte-identical to the base in all five, and `claim` is byte-identical in four.
  The fifth is word-diffed in full in section 3; the diff is one word in.
- **Subsumption tested mechanically, not assumed.** I ran `merge_blocks.py`'s own
  rule — whitespace-collapsed containment — over all eighteen notes. **Only three
  subsume**: `ANM-071`, `ANM-086` and `ANM-087`, which are pure appends. The
  other fifteen are in-place edits. An earlier draft of this file and of the
  block header both said nine, which was a guess from which edits I remembered
  writing rather than a measurement; the block header now says fifteen and names
  the three.
- **Every block claim shingled at six words against its own cited lines**,
  including the six lines this block newly cites, since widening `lines:` widens
  the text a claim could be echoing. **Two hits in eighteen claims**, and neither
  is new: `ANM-070`'s five regulator-family names, which the review already
  assessed as terminology with no synonym, and `ANM-071`'s known six-word run.
  `ANM-047` and `ANM-090`, the two records whose cited text grew most, carry
  none.
- **Doubled-word scan**, added after it caught a real defect — `ANM-104`'s "So
  so" — and then caught my first fix for it, which produced a different doubled
  "so". Run on the final block it reports zero doubled words and zero join
  defects across all eighteen notes, the block header and the amended claim.
- **The mitchell bibkey greped across every `research/*.yml` in the book**, to
  confirm the case is three records and not more: `ANM-086` and `ANM-087` on
  `PMC11923317` with no flag, `ANM-088` on `bio_63ab51657247` with
  `preprint: true`, and nothing else in any chapter.
- **Every note written by substring surgery, never retyped.** The block is
  generated by a script that loads each note as PyYAML parsed it and applies
  replacements that it asserts occur exactly once. Eighteen records and 29 edits
  — 18 asserted-unique substring replacements, 5 appends, 5 `lines:` changes and
  1 claim — every assertion passing. Nothing was retyped, so
  `ANM-071`'s curly quotation marks, the `tier:` strings and the `preprint: true`
  strings inside notes all survive untouched.
- **Line-label against read-log diff.** Every `L<n>` label in every note the
  block emits — including labels inherited from base text, since a patch replaces
  the whole field — was extracted and diffed against the log of lines this pass
  actually opened. Two labels came back unopened: `bio_06005ced71a3` L28, in
  `ANM-064`'s inherited tail, and `PMC4941388` L116, which I had read through a
  `grep` the log does not record. I opened both. L28 is `ANM-065`'s line and
  carries the span that record quotes; L116 is reference 19 and gives Shukla and
  Palli, which confirms the "another group" in `ANM-083`'s note. After that the
  diff is empty: **every line any note in this block names is a line this pass
  opened.** The same diff is what surfaced `PMC6142364` L105 and L111, which the
  `ANM-038` append names and which I had not read when I first wrote it; both
  were opened whole before this file was finished.
- **Ordinals and counts re-made from the lines.** Four markers on `PMC4941388`
  L49, with all four references then opened at L102–L104 and L116; four
  transcripts on `PMC8346542` L40, three genome-bearing termites on L13 and
  **five genome rows counted from Table 1 at L25–L31**; seven dsx-clade prefixes
  listed across that whole document; 21/5/16/9/7 and 41/38/3 on
  `bio_63ab51657247` L199 and L198 against the L194 header; four names on
  `PMC3496713` L3, two on `PMC5259850` L3, one on `PMC10745283` L3; seven columns
  and seven rows on `PMC4432959` L87–L94; 24 at `PMC6142364` L77 and again at
  L130, against 22 at L78; four groups and five algae on `PMC6142364` L68. Not
  one of these was taken from the review.
- **Joins and lost spaces.** Every note scanned for a double space, a full stop
  or comma followed directly by a letter, and a lower-to-upper transition inside
  a word. The first run returned 17 hits, every one of them a filename
  (`check_claim_echo.py`, `meta.json`, `merge_blocks.py`, `02-animals.yml`) or
  `bioRxiv`, so no join defect of that shape exists in the block. **The scan as
  first written missed a real defect of a different shape**, `ANM-104`'s doubled
  word, which is why the doubled-word pattern above was added to it; both
  patterns are clean on the final block.
- **The fifth haystack, read by hand.** Where a line was open to check a figure,
  the claim beside it was read for the source's wording as well, since that is
  the one leak no gate here can see. `ANM-047`, `ANM-104`, `ANM-090`, `ANM-088`,
  `ANM-081` and `ANM-083` were each read this way against their lines. The only
  such run found is the one already known and now documented, `ANM-071`'s six
  words; nothing new.

### The contamination shingle, and the residue left

Every field this pass wrote — each replacement string, each appended passage,
and the block's header note — was shingled at six words against four haystacks:
every corpus line this pass dumped and read; **every stored audit quote in every
`research/*.yml` file in the book**, not just chapter 2's; `REVIEW-2026-12-12.md`
in full; and `CORRECTIONS-2026-12-12.md` in full.

**Against stored audit quotes, book-wide: zero hits.** That is the haystack that
matters most and it is clean.

**Against the dumped source lines, successive runs found eleven spans and I
rewrote eight of them.** Rewritten: `ANM-038`'s rendering of the Fig. 3 legend's
threshold; `ANM-044`'s list of the three exception species; `ANM-070`'s
rendering of the abstract's pooled set; `ANM-083`'s rendering of the authors'
hedge; `ANM-064`'s rendering of L24's curated-genome clause; and, after the
`ANM-090` rewrite introduced them, a five-binomial species list that turned out
to reproduce the order of `PMC8346542` L19 — a line I had not even read when I
wrote it — now reordered and cut to the five genome-bearing termites. **Three
remain, and all three are defensible for different reasons:**

- the preprint DOI `10.1101/2024.10.10.617608`, on `ANM-086`, `ANM-087` and
  `ANM-088`. An identifier is the fact itself and cannot be restated.
- the four gene identifiers `Rspe_dsx`, `Mnat_dsx`, `Csex_dsx1`, `Csec_dsx2` as a
  list on `ANM-090`. Four identifiers are eight tokens however they are arranged,
  so every ordering yields a six-word run, and the misprint finding turns on
  printing them as L40 prints them.
- seven words of `PMC8346542` L13 on `ANM-090`, "three termites for which genome
  information is available". This one is a **deliberate quotation**, marked and
  attributed inside the note and nowhere near a claim, on the same ground as
  `ANM-071`'s exclusion list: the whole finding is the difference between the
  line's wording and the claim's, so paraphrasing the line would destroy the
  thing being recorded.

**One thing worth separating, because this pass did both.** Reordering a list to
break a shared span is cosmetic when the order carries the meaning, which is why
`ANM-071` refuses it. It is a real fix when the order carries nothing, which is
why the five-species list on `ANM-090` was reordered without hesitation. The test
is whether anything in the record turns on the sequence.

**Against the review, the first run also showed my sentences tracking the
review's own proposed wording in six places, and I rewrote all six**: `ANM-039`
and `ANM-046` ("the first of the two sponges"), `ANM-064` (the whole L24
sentence), `ANM-060` ("bare with no citation marker on it"), `ANM-081` ("no
species count anywhere on the line") and `ANM-083` ("what functional dsx work in
weaponed … has concentrated on"). One more, `ANM-058`'s "turned up", was
rewritten in the same pass.

**What remains against the review and the previous hand-back is residue of four
kinds, and I have read every hit:** record ids and id runs; script and file names
(`merge_blocks.py`, `check_claim_echo.py`, `ALLOCATION.md`,
`AGENT-BRIEFS.md`); the SCHEMA boilerplate the briefs ask for, above all
"SCHEMA note kind 3, this project's reading"; and — the largest group —
**spans of each record's own pre-existing note, which the review quotes back
verbatim in its "note says" blocks and which I deliberately kept.** `ANM-043`'s
area-under-the-curve clause, `ANM-060`'s "the 15 per cent for C. elegans",
`ANM-083`'s "must not be written as the isoform having no function",
`ANM-104`'s "Isaac Edery is the last name string on", `ANM-088`'s "the bibkey
and DOI are the journal version's" and `ANM-039`'s "a second measurement on one
species" are all base-file text. Preserving them is the point of a surgical
patch; rewriting them to satisfy a shingle would be churn, and would make the
diff unreadable. No hit in any of the four categories is a source's words.

The final counts: 24 needles, **0 hits against stored quotes book-wide**, 10
hits against source lines — six of them the preprint DOI on three records, four
of them the gene-identifier list on `ANM-090`, and nothing else — and 124
against the two project documents, all in the four categories above.

### Two disclosures about the checks themselves

- **A test merge in a scratch directory rewrites the real `references.bib`, and
  it took three merges before I noticed.** `merge_blocks.py` calls
  `build_bib.py`, which resolves its paths from the script's own location rather
  than from the working directory, so the first three of this pass's scratch
  merges rebuilt the repository's real `references.bib` in place. It came out
  byte-identical each time, because the real research files were untouched, and
  `git status` confirms `references.bib` unmodified — so nothing was damaged. The
  fourth and final merge ran against a copy of `scripts/` inside the scratch tree
  with `build_bib.py` replaced by a stub, which is how a scratch merge should be
  run. The gates were still run from the real `scripts/` directory, deliberately,
  so that `check_claim_echo.py`'s and `check_review_leak.py`'s haystacks stay
  book-wide. **A scratch merge is not as isolated as it looks**, and that is the
  most transferable thing this pass learned about the tooling.
- **`git status --porcelain` at hand-back**, read rather than assumed. Two
  untracked files are this pass's: the block and this file. **Nothing else in the
  repository is this pass's work** — four tracked chapter files are modified
  (`chapters/07-neuro-mendelian.qmd`, `chapters/12-proteoforms-drugs.qmd`,
  `chapters/13-accounting.qmd`, `chapters/99-glossary.qmd`) and four further
  untracked review files exist, all of them from a pass running beside this one.
  I did not open, edit or stage any of them. `git diff --stat` lists only those
  four chapter files, so `research/02-animals.yml` and `references.bib` are both
  untouched.
- **`paperclip --version` was read, not copied.** It reports 0.9.11, which is the
  version the review also records; I checked because carrying a version string
  out of another document is exactly the kind of inherited fact the briefs warn
  about.

## 10. What I did not reach

**Nothing on the work list.** All sixteen items are done, both questions the
dispatch set are settled, and `ANM-038` is amended beyond them. There is no
half-written record anywhere: the block is generated from one script in one run,
and every one of its 29 edits asserts its target occurs exactly once, so a miss
exits without writing rather than producing a partial block.

Four things remain owed that are nobody's record, and three of them the previous
pass already listed. I did not start any of them, and none is a leftover of this
pass's own items:

1. **`resolve_metadata.py` on the four `RESOLVE_FROM_DOI` sources** —
   `51140398` (`ANM-050`), `83896468` (`ANM-066`–`ANM-068`), `83896466`
   (`ANM-069`–`ANM-070`) and `83941447` (`ANM-105`). `ANM-070` is in this block
   and its source block still carries the placeholder, correctly: SCHEMA says do
   not write a byline that `meta.json` does not carry, and that `meta.json` has
   neither authors nor journal. This is the orchestrator's run, not a record
   amendment.
2. **The `ALLOCATION.md` generator run** that `ANM-088`'s note now says is owed.
   The note is dated so that the run makes it stale in a visible way rather than
   wrong in an invisible one.
3. **The bibliography repair on `mitchell2025dungbeetlesexcascade`** — one key
   for two versions. The ruling is now recorded on all three records so the prose
   is safe in the meantime, but the repair itself is a bibliography job.
4. **The expressed-sequence side of the chapter 2 against chapter 3 comparison**,
   which the previous pass established belongs in
   `research/03-plants-fungi-other.yml` and not in a block for
   `research/02-animals.yml`. Unchanged by this pass and not reopened.

Two things I considered and consciously did not do, so that nobody reports them
as missing.

**Widening `ANM-044` to `PMC6142364` L22** — not needed in the end, because L34
carries the same clade label, is free book-wide and is now cited. L22 would have
created a shared-anchor pair with `ANM-045` and a reciprocal declaration on a
record outside this work list; L34 costs nothing.

**Chasing the Fig. 7 legend's other numeric disagreement with the Methods.** L78
puts the test dataset at 9,318 exons where L130's one third of 18,678 is 6,226, a
second inconsistency inside the same legend. No record in the book carries either
figure, nothing in chapter 2 rests on them, and `ANM-043`'s note does not need
them to settle the species count. It is recorded here so a later pass meeting
that legend knows it has been seen and set aside rather than missed.

## For the orchestrator

The block is **not** marked `.merged` and has not been applied to
`research/02-animals.yml`. It merges cleanly onto the current file — tested four
times on scratch copies, the last of them on the final block, 18 replaced and 0
problems each time — and it adds no ids, so nothing collides with `ANM-115`,
`ANM-116` or `ANM-117`.

**Merge it once.** The merge leaves a `.merged` marker beside the block and the
guard then refuses a second application.

**Collision surface, measured rather than estimated.** Every one of the eighteen
notes is written by this block, and **fifteen of them are in-place edits**: only
`ANM-071`, `ANM-086` and `ANM-087` contain their base note verbatim and would
subsume under `merge_blocks.py`'s own rule, which I ran over all eighteen rather
than counting from memory. For the other fifteen the merge will refuse if another
pass has also written the note. By the ruling in `research/AGENT-BRIEFS.md`, a
later pass that also writes one of these notes folds this block's note in whole
and appends; it does not reconcile. Treat all eighteen ids as the surface.

**For the prose merge that follows.** The three figures in the corrected tree
draft that rest on `ANM-047` can now be checked by a reader who opens the
record's anchor, which was the point: both denominators have a cited line under
them, and nothing in those figures changes, because that claim does not change.

Four things a writer should carry out of this block that were not in the records
before:

1. **`ANM-090`'s claim changed.** Any draft sentence saying only three termite
   genomes were available came from the old wording and is wrong; the paper's own
   Table 1 lists five.
2. **`ANM-043`'s training-set count is 24**, anchored at L77 or L130, and never
   22.
3. **The dung-beetle work takes no publication adjective** anywhere in the
   chapter, on any of its three records.
4. **`ANM-058` and `ANM-070` no longer offer promotable facts** where they
   previously appeared to. A draft sentence leaning on "a signature of binding
   means a motif enrichment", or on the fifteen-leader repertoire being why the
   finding landed in that species first, is stating this project's reading and
   must either say so in the book's own voice or come out.
