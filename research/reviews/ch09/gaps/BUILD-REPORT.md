# The genome assembly, the frozen annotation inside a device, and what
# laboratories measurably use

`research/reviews/ch09/gaps/BUILD.yml`, 38 records, `CAT-600` to `CAT-637`,
plus 11 leads. Three subjects: the genome assembly as a variable (`CAT-600` to
`CAT-611` and `CAT-634` to `CAT-637`), annotation inside an approved diagnostic
device (`CAT-612` to `CAT-621` and `CAT-633`), and what clinical laboratories
report using (`CAT-622` to `CAT-632`).

**Id range.** The highest `CAT-` in use when this pass began was `CAT-518`. A
sibling gap agent wrote `gaps/TREE.yml` six minutes earlier and had already
taken `CAT-540` to `CAT-571`; this block was renumbered off that collision and
sits at 600 to 637, which leaves 519 to 599 free.

## What was established

### 1. The assembly is a variable, and the corpus holds more than the review named

Every pointer in `R2.md` section 3.1 verified when the line was opened.

- `PMC9007741` L46 is the design statement: the joint transcript set is tied to
  GRCh38 on purpose and the projects intend to keep it that way (`CAT-600`).
  The line is a whole paragraph carrying three findings, so three records share
  it with disjoint spans, declared on all three. L45 supplies the GRCh38
  assembly errors that stop a small share of protein-coding genes being matched,
  and the indefinite postponement of the next build (`CAT-603`).
- `PMC13331350` L39 is a second, independent anchor for that postponement, four
  years later, with the version history: issued December 2013, fourteen patches
  since, major number unchanged for over twelve years (`CAT-604`). What a patch
  may contain is a separate record because it is the part that bears on
  annotation stability: 69 new scaffolds with inversion haplotypes, plus new
  gene and allele representations (`CAT-605`).
- `PMC10055485` L61 verified exactly: coordinates, gene presence, symbols and
  exon-intron structures all differ, with no standard artefact-free coordinate
  translation (`CAT-606`).
- `PMC11701607` L124 verified, and gives the other project's own position:
  human annotation stays on GRCh38 and the GRCh37 copy is a computational
  liftover produced elsewhere (`CAT-607`).

- `PMC13331350` L13 verified too: the mouse precedent, where the one
  coordinate-changing update in eight years forced a remap across an ecosystem
  (`CAT-608`).

Beyond those pointers, three things the corpus holds that `R2.md` did not use.
The survey paper states the update policy in its own voice and dates both
builds, 2009 and 2013, which `R2.md` takes from the other project's paper
without the years (`CAT-609`). A 2026 measurement of what reciprocal liftover
actually costs (`CAT-610`, `CAT-611`), whose exon-to-intronic shift count is the
annotation-level half and the more useful for this chapter: 304 and 156 allele
pairs that sit in an exon on one build and an intron on the other with the call
unchanged.

And third, found by the search that lead 8 would otherwise have asserted
without running, **a professional body's quality assurance bulletin on the
transition itself** (`PMC12310396`, 2025), which is the regulated-practice material on the
assembly that the chapter has none of:

- it states that mapped versions of the joint set's transcripts do exist for
  GRCh37 but may differ through sequence or alignment differences and should be
  treated with caution in clinical work (`CAT-634`) — the second and better
  anchor for the bound below, because it is the accrediting community speaking
  to the laboratories rather than the projects speaking about their own product;
- it tells a transitioning laboratory to mask false gene duplications that
  GRCh38 introduced, and names three medically relevant genes: CBS, KCNE1 and
  CRYAA (`CAT-635`). The newer build is not simply the better one;
- it states the operational cost: some or all of a laboratory's information
  systems may have to carry both builds, potentially indefinitely (`CAT-636`);
- and that the move is not a single event, the consortium continuing to update
  GRCh38 with more than 11,000 issues resolved so far (`CAT-637`).

### 2. The device

`fda_d5245f767e6b` is `P230011`, the summary of safety and effectiveness data
for TruSight Oncology Comprehensive, approval notice dated 21 August 2024. It is
a premarket **approval**, not a clearance, and `SYNTHESIS.md` calls it cleared.

Everything `R2.md` reported about the annotation is in the document:

- static, non-updatable annotation databases for the tumour mutational burden
  calculation, with an updatable RefSeq inside the device's knowledge base for
  tumour profiling variants (L77, `CAT-614`);
- fusions named against a static transcript database the document identifies as
  GENCODE Release 19 (L78, `CAT-615`);
- splice-variant calls annotated against a static, non-updatable RefSeq for
  downstream companion diagnostic calling, with an updatable pass for tumour
  profiling (L79, `CAT-616`);
- splice calling by subtraction (L72 to L73, `CAT-617`);
- and alignment of both DNA and RNA reads to **hg19** (L67, L69, `CAT-613`),
  which `R2.md` reported and `SYNTHESIS.md` dropped.

That last one is the sharpest sentence available to this chapter: a device
approved in 2024 is annotated on the build the two reference projects have said
they will not maintain their joint clinical set on. Both halves are anchored.
The juxtaposition is the book's own and is marked as such on `CAT-613`.

### 3. The survey

`PMC8683622`, 788 responses from 32 countries, fielded by Ensembl in 2018 and
published in 2021. The denominators are their own record (`CAT-630`: 285
clinical, 503 non-clinical, by one self-description question), as is the fact
that no per-question denominator exists because questions were optional
(`CAT-622`).

The counter-intuitive result holds: the leading priority for a transcript
sequence was that it match the reference assembly, at 48 per cent, and under 10
per cent prioritised that it never change (`CAT-627`), with only 6 per cent
choosing never to update (`CAT-628`). Better still, the authors wrote the
opposite expectation into the paper before reporting it (`CAT-629`), so the
chapter can cite the expectation rather than assert that the result is
surprising. That contrast is imperfect and `CAT-629` says why: the assumption is
about clinical laboratories and the stability figure has no clinical split.

## What the reviewer got wrong

Each item below is attributed to `R2.md` or to `SYNTHESIS.md`, because they do
not agree and `R2.md` is the more careful of the two.

1. **"A laboratory on the older build cannot see the newer reference at all"**
   is `SYNTHESIS.md`, not `R2.md`. `R2.md` line 99 reports the GRCh37
   position accurately, including the 5 per cent sequence difference in mapped
   transcripts, and its line 103 says only that the joint set is not on the
   liftover file. `PMC9007741` L46 does not support the stronger reading: a GRCh37 RefSeq
   annotation refreshed in March 2022 carries markup for the representative
   transcripts, including ones mapped across from version 0.95 of the joint set,
   and a comparison against the other project's GRCh37 annotation is published.
   What a GRCh37 laboratory does not get is a set *generated* on that build.
   `CAT-601` records the bound and `CAT-634` corroborates it from the
   professional body.

2. **The clinical GRCh37 share is given twice in the paper, with different
   figures.** `R2.md` reports 71 per cent. That is the results text (L32); the
   legend of the figure meant to display it (L33) says **45 per cent**, with
   GRCh38 at 19 and 13 per cent respectively. The non-clinical figures agree
   between the two. `CAT-626` carries both and says they disagree. This needs a
   ruling; the chapter should use the body figure, because a caption may not be
   the sole anchor for a fact, and should not print either without saying the
   paper gives two.

3. **"Under ten per cent prioritising that the annotation never changes"** is
   not a clinical figure, in either report. L29 gives it across all respondents,
   pooled over two questions, about a transcript *sequence*, and no body line
   splits it by group. The 6 per cent at L38 is also across all respondents and
   comes from a different question. `CAT-627` and `CAT-628` scope both.

4. **"An updatable RefSeq only for the non-claim tumour-profiling output"**
   (`R2.md`, repeated by `SYNTHESIS.md`) is not what the document says. Tumour
   profiling is a claim: the regulator calls it one at L321 and assesses it as a
   probable benefit at L788. The lower levels carry a weaker claim, stated as
   not prescriptive or conclusive for labelled use, not none (`CAT-620`,
   `CAT-618`, `CAT-633`).

5. **"Junctions matching the frozen annotation are filtered out"**
   (`SYNTHESIS.md`). The document says junctions matching **a database of known
   transcripts** are filtered out and never names that database. A
   within-document grep with the case spelled out finds no other mention of it,
   and the two releases the document does name are named for annotation, not for
   this filter. `R2.md`'s own summary of the subtraction is accurate and
   complete, including the non-tumour baseline, the allow-list and the read
   support; it is the compression that lost them (`CAT-617`).

6. **`R2.md` dates GENCODE Release 19 to 2013** (its line 132). The document names the release
   and nowhere dates it, so that date is the reviewer's and not the source's.
   Lead 1 says what would anchor it.

## What the corpus cannot support

- **The inference that a real transcript absent from the frozen release becomes
  a reported somatic variant.** `R2.md` states it as a conclusion and flags it
  as stronger than its first draft; `SYNTHESIS.md` repeats it as established.
  Four things stand between the annotation and the report, all on lines that
  were read. The annotation is not the only subtrahend: a junction present in
  non-tumour material is removed whether or not it is annotated. A junction
  credited with oncological function survives either filter. A survivor is kept
  only on sufficient read support. And the device's entire splice output is
  **one** targeted variant, EGFRvIII, in one gene (L788, L321). The chapter may
  argue the inference in the book's voice; it may not attribute it to this
  document. `CAT-617` says so in a note marked as this project's reading.
- **How old GENCODE Release 19 was at approval.** The document names the release
  and never dates it. Lead 1.
- **The DOI of `PMC10055485`.** The corpus holds only the arXiv-deposited
  preprint copy, whose `meta.json` carries a null DOI. SQL title match and
  `search -s abstracts` both return that copy alone. A Crossref title query
  through a web fetch returned no matching item and the two narrower follow-up
  queries were denied by this session's permission system, so the record carries
  `RESOLVE_FROM_DOI` and `preprint: true`. **This is untested ground:** the
  placeholder has only ever been used in this project's `authors` and `journal`
  fields, and `build_bib.py` copies any non-empty `doi` straight into
  `references.bib`, so it must be resolved before the next bibliography build.
  PMID 36994150 is the handle. Lead 3.
- **Why the clinical percentages exceed 100 per cent.** The multiple-select
  wording for that question lives only in the figure legend. Lead 4.
- **A usage measurement later than the 2018 fielding.** One keyword search
  returned none; it did return a 2020 exome-reporting survey of diagnostic
  laboratories in China that was not opened, so the negative is scoped to that
  one search and is not an absence. Lead 8.
- **A named gene where the build choice is visible.** The professional body's
  table names loci whose liftover is affected by correcting the older assembly,
  but that is a table row and this project does not build a claim on one. Lead
  9.

## Overlap with chapter 10, declared

`fda_d5245f767e6b` is already cited by eleven records in
`research/10-variants-qtl.yml`, which read it for measured performance rather
than for annotation. This block reuses that file's source block and bibkey
unchanged. Two anchors are shared across the two files and declared on this
side: L19 (`VAR-430`) and L72 to L73 (`VAR-432`, which quotes the span on L73
that `CAT-617` does not touch). `CAT-617` and `VAR-432` state the same mechanism
for two different arguments; the duplication is deliberate and declared rather
than hidden, because chapter 9 is the chapter whose thesis it is.

## Gates and self-checks

`verify_claims.py`: 38 of 38, zero problems, every quote byte-exact.
`check_claim_echo.py`: zero. `check_claim_digits.py`: 31 claims with a number,
zero carrying a figure off their cited lines. `merge_blocks.py --dry-run`: 38
added, 0 replaced, 0 problems. The block was then merged onto a scratch copy of
`research/09-catalogs.yml` and the checks re-run on the merged file: 458 claims
verified with zero problems, 458 with zero echo, and 31 of this block's claims
with a number, none off its cited lines. `references.bib`, the base research file
and the block were all checksummed before and after the merge, and none changed.

Every quote was sliced out of a local dump of the corpus read by
`scratchpad/ch09-gaps-BUILD/build.py`, never retyped, which is why
byte-exactness holds. Every bibliographic field came either from a source block
this project had already resolved or from the document's own `meta.json`; one
multi-word surname and four hyphenated given names had to be special-cased in
that conversion and were checked by eye.

**Shingling.** Every field written here was shingled at six words against three
corpora: the local dumps of the corpus lines this pass opened, `R2.md`, and
every stored quote in the block. The first run returned 38 matches against the
source lines, 6 against `R2.md` and 10 against the records' own quotes,
concentrated in four claims that had stayed too close to their lines; a second
run after the new records returned 10, 6 and 6. All were reworked and the check
now returns zero against all three. Each rewritten field was word-diffed against
its previous text and read for drift. That caught five places where a rewrite
had moved away from the source: "would be a challenge" had become "would fall
hard on"; a consortium's "alternative versions" had become "rival" assemblies;
"could cause discordance" had become "would diverge"; a gloss of "null-null" as
"neither build yielded a call" appeared on no line that was read; and L73's
"kept" had become "reported". All five were put back. The residue left
deliberately is numbers with the nouns they count, record ids, tier strings,
release and gene names, and the boilerplate the brief asks for.

**One truncation, disclosed.** Lead 9 was first written from a `paperclip grep`
hit truncated at 170 characters, and it named two genes on that basis. The line
was then opened whole, which added a third gene and the actual mechanism for
each, and the lead now records that the line was read whole. No claim rested on
a truncated read; the table rows and grep hits that were only ever located, not
opened, are named as such in the leads.

**Label diff.** Every document-and-line label appearing anywhere in these
records, inside notes and figure ideas as well as in `lines:`, was extracted and
diffed against the reads actually made. The check initially came back clean for
the wrong reason: it was counting `paperclip grep` dumps as reads. With grep
dumps excluded it flags exactly two labels, L104 and L109 of the device
approval, named in `CAT-617`'s note, which says in the same sentence that those
lines were not read in this pass and that `VAR-452` in chapter 10 records them.
Nothing else in the block names a line this pass did not open.

**Note kinds.** Every note is marked with which of SCHEMA's three kinds its
caveats belong to, and the marking is applied by rule in the builder rather than
by hand so that nothing is silently left unclassified: kind 2 and kind 3 by the
phrases this block uses for them, kind 1 as a pointer to a source line the
record does not itself cite, which is exactly a fact that is readable and
therefore promotable. Fourteen notes carry nothing but a tier description and a
scope statement and are marked as carrying none of the three.
