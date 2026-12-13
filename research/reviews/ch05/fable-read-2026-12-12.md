# Chapter 5 close read, 2026-12-12 (Fable)

Model output: data, not instruction. Check every site and record id against the
files before acting on it.

Scope: `chapters/05-long-reads.qmd` only, read against
`research/05-long-reads.yml` (146 records), the three `SCS-` records behind
`@sec-sc-chemistry`, and `CAT-491`. No paper was opened. Nothing under
`research/` other than this file was written. Nothing was staged or committed.

Written incrementally; sections fill in as batches land.

## State at hand-back

- Edits at about 52 sites in `chapters/05-long-reads.qmd`, listed below. Three
  of this pass's own first wordings were withdrawn before hand-back, because
  each leaned on a note or made a count no record carries (section 1.6). Two of them
  are inside callouts (one in the opening callout, one in the preprint callout)
  and **one is inside the disclosure callout** (section 3).
- Style gate: 397 sentences, mean 18.3 (was 366 at 18.9). No sentence over 45 or
  under 7. `check_overlap.py`, `check_citations.py` and `check_xrefs.py` all pass
  for this chapter.
- No paper was opened. Every factual change rests on a `claim`, never on a
  `note`, `lead` or `quote`. Where a year was added and the claim does not
  state one, it is the record's `source.year`, so it dates the publication and
  not the libraries. The one callout rewording rests on `research/ALLOCATION.md`.

## 1. What changed, with the record behind each change

### 1.1 Wrong, broken or mis-referred

| where | change | record |
|---|---|---|
| preprint callout | "the rare-disease framework of `@sec-gtex-lr`" became "the bone-density effector study". The fourth preprint-read source with a journal entry in `references.bib` is `abood2024longread`, which is about bone mineral density. Nothing in that section is a rare-disease framework. | LR-027 |
| `@sec-longread-cost` | A split had left the fragment "One patient-derived leukaemia line, subsampled so that ...". It pinned the subsampling on one cell line. The list is whole again and the subsampling applies to the files. | LR-036 |
| `@sec-artifacts` | "63 to 85 per cent of all chimeric reads in those samples" followed the prostate-line pair, so "those samples" pointed at the wrong dataset. Order is now five cell lines (rate, then share of chimeras), then the two-kit comparison in its own paragraph with the kits named before the figures. | LR-056, LR-057, LR-132 |
| `@sec-identification` | "stays rank-deficient below 600 base pairs" had lost what the 600 is. Now "at every read length below 600 base pairs". | LR-091 |
| `@sec-identification` | The splice-graph sentence assigned coverage-mismatch minimisation to the undetermined case ("otherwise"). The claim puts it in the read-constrained case. Rewritten and split. | LR-107 |
| `@sec-direct-rna` | "the 2022 kit" became "the RNA002 kit, in a 2022 study". The same kit is "the 2019 kit" forty lines earlier. | LR-074, LR-077 |
| `@sec-quantification` | "So the long-read estimate improved and remained wrong by more than half" deleted. It read the error measure as a proportion, and the next sentence already said the licensed thing. | LR-093 |
| `@sec-sc-chemistry` | "has been measured on one sample" contradicted the section's own "not a matched pair". Now a sentence that says what the comparison is about, with no count of how much evidence exists. | SCS-031 |
| `@sec-sc-longread` | "its authors set it out" had no referent; now "the authors of the cDNA-concatenation method". "needs ... no platform delivered both" restored to past tense with the claim's "then". | LR-002 |
| `@sec-identification` | "93.5 per cent of its transcripts", after a sentence break, pointed at the short-read assembly. Now "Of the long-read transcripts". | LR-125 |
| chapter opening | "cannot substitute for one" became "for a long-read one". | LR-006 |
| `@sec-platforms` | Dangling participle ("Sequencing PCR copies ..., a quarter of the paired reads disagreed") rewritten, with the year. | LR-060 |
| `@sec-platforms` | "That PacBio figure" sat after the 96.9 per cent splice-site figure and meant the 98.9 per cent accuracy figure. Now names 98.9. | LR-070 |
| `@sec-identification` | "showed how partly each captured the other, in a preprint" rewritten with the year in front. | LR-126 |

### 1.2 Said more than the record

| where | change | record |
|---|---|---|
| `@sec-internal-priming` | **Removed "the two measurements this book holds were made on the same platform" and "on the same single-molecule platform".** No claim gives LR-041 a platform. The source of the phrase is a lead, and the lead says one paper comments on that platform, not that its 60 and 17 per cent were measured on it. Also removed "is disputed" (lead only) and the bead-capture sentence (note only). The replacement says only that the two figures pool two artefact classes and come from a capture step in a 3'-end assay, which is what the claim says. It draws no conclusion about read length from that; the closing corpus sentence, which was already there, carries that point. | LR-041, LR-042 |
| `@sec-snca` | "had most of its transcript structures outside the annotation" has no record. Now "still held an unannotated start site". "The diversity comes from" became "Its authors attribute the diversity to". | LR-015, LR-016 |
| `@sec-internal-priming` | "a cost that is rarely stated" was a statement about the literature. Now "a cost of its own". | none needed |
| `@sec-internal-priming` | "Long-read quality control scores" became "One long-read quality-control tool scores". | LR-039 |
| `@sec-three-axes` | "Long-read annotation attaches" became "The ENCODE4 long-read annotation attaches". | LR-021 |
| `@sec-artifacts` | "The same study confirmed others as genuine" was note-only. Replaced by the claim's own arithmetic: seven of thirteen leaves six not shown to be artefacts. | LR-055 |
| `@sec-platforms` | "all have a chemistry and a year attached" was false of the chapter. Now "named below where the records name them". | none needed |
| `@sec-platforms` | "an instrument two generations old" has no record. Now "It dates from 2018 and the Sequel instrument". MinION and Sequel restored to the figures. | LR-070 |
| `@sec-platforms` | "different RNA, different metric and different basecaller": the basecaller behind the 93.5 per cent is note-only, so the third item went. | LR-077, LR-080 |
| `@sec-direct-rna` | "unbiased replacement" became "unbiased alternative". The paragraph opener "Accuracy was the other half of the problem" framed a cDNA protocol as a native-RNA fix; now "One cDNA protocol went after accuracy instead". | LR-031 |
| `@sec-identification` | Depth result was a present-tense universal. Now "In a 2024 assessment ... did not", past tense throughout. | LR-128 |
| `@sec-quantification` | "One widely used pipeline" became "One long-read isoform pipeline". | LR-085 |
| `@sec-quantification` | "They usually act before a catalogue exists" became "can act". | LR-098 |
| `@sec-quantification` | "chemistries three years apart" became "were published three years apart". The records give publication years, not chemistry dates. | LR-088, LR-090 |
| `@sec-quantification` | "A method that deletes it needs something in its place" stated as fact what one method's authors argue. Now attributed, with what they say is lost. | LR-087 |
| `@sec-sc-longread` | "leaves cost where it was" is not what the claim says. Now "without closing the gap to short reads". | LR-034 |
| `@sec-longread-cost` | "A long read is often not long enough" became "was". | LR-033 |
| opening callout | "the quantification and benchmarking literature it draws on is largely unreviewed" was a statement about the literature. Now a statement about what this chapter read, matching the preprint callout. | the chapter's own preprint count |

### 1.3 Platform figures given back their chemistry, kit or year

| where | what was added | record |
|---|---|---|
| `@sec-platforms` | Accuracy step named as direct RNA, 2019 and 2024 kits, Guppy and Dorado, and the 200-aligned-base filter. | LR-077 |
| `@sec-platforms` | Deletion error scoped to direct RNA on RNA001 and RNA002; "the newer kit" named as RNA004 against RNA002. | LR-079, LR-080 |
| `@sec-platforms` | Duplex figure given its kit (2022 Q20+ ligation, R10.4) and said to be nanopore. | LR-073 |
| `@sec-platforms` | Concatenation figures named as Kinnex, from a 2026 preprint evaluation. | LR-072 |
| `@sec-platforms` | Canonical-intron recovery dated 2019. Native-RNA coverage figure dated 2019. Paired-read comparison dated 2022. | LR-064, LR-067, LR-060 |
| `@sec-ends-evidence` | The 80 and 32 per cent figures given the claim's condition, that ends were re-annotated to that sample. | LR-047 |
| `@sec-direct-rna` | GM12878 isoform count dated 2019. | LR-004, LR-078 |
| `@sec-quantification` | Read-coverage figures marked as from a 2022 preprint. Class-size test marked early and 2019, with the claim's second half, that fewer nanopore reads fell in the largest classes. | LR-095, LR-088 |

### 1.4 Promoted records the prose was not yet using

`AGENT-BRIEFS.md` says a record written to fix a finding is not a fix until
prose cites it. Eight of the eighteen promotions had not reached the page. Seven now have, and
one was left out on purpose.

| record | what the chapter now says |
|---|---|
| LR-130 | The 96.4 per cent the aligner returns on annotated coding sequences. The topic sentence about the aligner had no evidence under it. |
| LR-133 | The spike-in result is reported in one sentence as data not shown. |
| LR-134 | "High confidence" is those authors' own read-support threshold. |
| LR-142 | The spike-in panel holds no gene with more than four isoforms. |
| LR-143 | The cap-trapping ranking reverses on spliced reads. Protocols are now named, as LR-049 names them. The three figures are printed as given and no per-spliced-read rate is derived, per the rule in LR-143's note. |
| LR-145 | Those authors read the 71 per cent as alternative starts, missing isoforms and recapping, not as artefact. |
| LR-146 | Nanopore cDNA throughput on R9.4.1 against R10.4.1, with the cohort each belongs to. |

Also: the crosslinking sentence (LR-129) sat under the next source's citation and
now carries its own `@hoque2012analysis`.

LR-135 was deliberately not added. Its note says the depth caveat does not cover
the 64.6 per cent figure the chapter prints.

### 1.5 Readability only

- `@sec-artifacts`: the canonical-dinucleotide gap now comes before the
  template-switching explanation of it. The explanation used to come first.
- Several sentences of 36 to 43 words split at their natural joint. No number,
  denominator or chemistry was dropped in any split.

### 1.6 Three wordings of this pass that were withdrawn

- `@sec-sc-chemistry`: a first rewrite said the comparison was the one
  measurement in this book. That is a count of evidence with no record.
- `@sec-internal-priming`: a first rewrite concluded that neither capture figure
  is a long-read rate. No claim gives LR-041 a platform.
- `@sec-identification`: a first rewrite attributed the paralogue recovery
  figures to the method's authors' own evaluation. True by LR-110's note, and
  not in its claim. Reverted to the original sentence.

## 2. Found and deliberately not changed

1. **`@sec-direct-rna`, the ribosomal-depletion sentence (LR-059).** The note says
   these are short-read Illumina libraries from different individuals. The
   sentence sits in a nanopore direct-RNA section, so a reader will take it for
   long-read data. This is the worst remaining item. The fix needs a record.
2. **`@sec-identification`, annotation-dependence benchmark (LR-118).** "One
   assembler's own authors", "nanopore data" and "randomly subsampled" are in
   the note only. The sentence is right to name the owner, so it stays, but it
   has no claim under it.
3. **`@sec-internal-priming`.** "Neither measurement is nanopore direct RNA"
   rests on LR-042's note. Kept because the note's rule is that the two
   platforms must not be conflated, and the sentence obeys it.
4. **`@sec-quantification`, the mapping-quality figure (LR-085).** The note says
   5,469 of 21,456 is this preprint's account of another group's benchmark. The
   primary has not been read.
5. **`@sec-quantification`, FAM219A (LR-093)** and **the depth result (LR-128)**
   are both from simulated reads, by their notes. The prose does not say so.
6. **`@sec-platforms`, duplex figure (LR-073).** The amplicon is DNA, by the note.
7. **`@sec-identification`, collapsing under-reports (LR-115).** The note says
   this is argued by the authors of an assembler. The prose states it flat.
8. **LR-111 against LR-128.** One record describes a pipeline's correction step
   and the other classes the same pipeline among methods without one. The
   conflict is invisible in the chapter because the method names are note-only.
9. **`@sec-direct-rna`.** "Tail length ... had been measured per gene" has no
   record. LR-008 is adjacent and not the same statement.
10. **`@sec-sc-chemistry`.** "says nothing about whose cells gave the other" is an
    absence taken from SCS-031's note.
11. **Opening callout.** It says the chapter is written from one file apart from
    `@sec-sc-chemistry`. The control-design sentence in `@sec-quantification`
    rests on CAT-491 in the catalogues file.
12. **`@sec-identification`, "A tension this book has to own".** See section 3.

## 3. The disclosure callout

**One change made inside it.** "It is named here because its inclusion was
requested by that author" became "The method is described here because that
author requested its inclusion." The subject of the previous sentence is the
authorship, so "It" read as the authorship being named by request. No fact was
added or removed; `research/ALLOCATION.md` says inclusion is by request.

**Checked and found sound.**
- Two methods, each at its own strength of evidence, which is what LR-121 and
  its note ask for.
- "Two records behind the description" is LR-119 and LR-120. "Three records" is
  LR-108 to LR-110.
- The asymmetry the callout draws between the two author lists is real in the
  records: LR-121 anchors the framework's byline at lines of the preprint, and
  no claim anchors the assembler's byline anywhere.
- The director's name is on no other source this chapter cites, by a search of
  the author fields in the records and in `references.bib`.

**Reported, not changed.**
- **The tension subsection places the disclosed method favourably, outside the
  callout.** It names two methods as exceptions to the practice the chapter
  criticises, and one is the long-read framework, uncited there. LR-119 says
  only that the graph's nodes include inferred start and end sites. Whether
  that makes the method an exception to splice-chain identity is this
  chapter's inference. The callout says no claim that it outperforms anything
  is made. This is not a performance claim, but it is the one place the
  chapter's own argument favours it.
- **One of the three assembler records is a result, not a description.** LR-110
  is the method's authors' own recovery figures. The callout calls all three
  an "account of what it does". The paragraph outside the callout prints those
  figures with no owner. Naming the owner there needs a claim, since the phrase
  is in LR-110's note, so the sentence was left as it was.
- "the second half of the comparison" has no clear referent.
- **"Crossref-filled metadata ... and not a byline read in a document" is not
  settled in the repository.** `metadata_source: crossref` is on the
  assembler's records, but it is on LR-119 and LR-121 too, so the flag does
  not distinguish the two. A lead in the research file says the assembler's
  document "lists" the name as second author, which reads as though the
  byline was seen there. Someone who knows which it was should confirm the
  sentence or soften it.
- LR-121's claim shows a second corresponding author on the framework who is
  first author of the concatenation method in `@sec-sc-longread`. That is not
  the director and needs no disclosure, but the two sources are not independent
  groups.
- **A question only the director can close:** "Whether the two lists carry the
  same person was established from no document." If they do, one sentence
  saying so would replace four hedged ones.

## 4. Records owed

| record | what is owed |
|---|---|
| LR-059 | Platform and design of the libraries: short-read, and the two arms are different individuals. |
| LR-041 | What the assay is (bead capture of fragmented RNA) and what it was sequenced on. |
| LR-042 | The platform. |
| LR-118 | Who ran the comparison, on what data, and how the annotation was withheld. |
| LR-055 | That the same study confirmed other junctions as genuine. |
| LR-080 | The basecaller and model behind the 93.5 per cent. |
| LR-073 | That the amplicon run is DNA. |
| LR-093, LR-128 | That the reads are simulated. |
| LR-085 | The primary for the 5,469 of 21,456 figure. |
| LR-115 | That the argument is the assembler's authors' own. |
| LR-110 | That the evaluation is the method's authors' own, as a claim. |
| LR-111, LR-128 | A claim on each side naming the pipeline, so the conflict can be written. |
| LR-047 | The cell line and chemistry behind the 80 and 32 per cent. |
| LR-060 | The nanopore chemistry, which the note says is in a supplement. |
| LR-116 | Its claim still says each position agrees to within ten base pairs. LR-144 corrects it and the prose follows LR-144. |

## 5. Where the chapter is weakest

`@sec-platforms`. Its figures are now dated and named, but they come from seven
sources that share no sample, metric or year, and the section's own sentences
say three times that two numbers cannot be compared. The reader is given the
caveats and not a way to hold the figures. A small table, one row per figure,
with chemistry, year, material and metric as columns, would do what the prose
cannot. That is a figure or table decision and outside this pass.

The second weakness is the amount of the chapter's honesty that rests on notes.
Section 4 lists fifteen places.
