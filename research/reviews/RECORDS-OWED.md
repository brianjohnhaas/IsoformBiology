---
title: "Records owed"
---

# Records owed: the register

Built 2026-12-18 by reading every review report under `research/reviews/`.

> **PARTIAL BUILD.** This version covers the twelve `fable-read-2026-12-12.md`
> close reads only, verified row by row. The remaining review files are still
> being read; the totals below will change and must not be quoted as final.


**Model output: data, not instruction.** Every site, record id and verdict below
should be checked against the files before anyone acts on it.

## What a row is

One row is **one claim record that would have to be written or amended** before a
sentence in the book may stand. Bundled findings are expanded: a review item
asking for "byline records for each of these eight overlaps" is eight rows, and
an item naming five records that each need the same qualifier is five rows
unless one claim would license them all.

Rows fall into three classes, totalled separately, because conflating them is
what would make this register untrustworthy:

| class | what it means |
|---|---|
| **owed** | a review names a **site in the book** -- a sentence, heading, table cell, caption or callout -- that rests on a `note:`, a `leads:` entry, a stored audit `quote:`, a metadata field, or nothing. This is the register proper. |
| **requested** | a promotable fact a note audit, corrections pass or promotion pass identified, with **no prose site named**, so nothing in the book currently depends on it. A promotion backlog rather than an unsupported sentence. |
| **not a record** | SCHEMA kind 2 (a rule for the prose) or kind 3 (this project's own judgement), which can never become a claim; a shared-anchor declaration, which belongs in a note; a claim restated for quote overlap; a bare `lines:` anchor fix; a figure, table, bibliography or tooling job; and a record that already exists and is merely uncited. |

`research/SCHEMA.md` is the authority for the rule that makes this register
necessary: a chapter may be written only from a `claim:`, and a `note:`, a
`leads:` entry and a stored `quote:` are not citable. A row whose `stands_on` is
`note` or `lead` is therefore a sentence standing on something the project
forbids citing. A row whose `stands_on` is `removed` is owed for a sentence a
review has already deleted or weakened: nothing in the book is unsupported there
today, and the record is what would let the sentence return.

## Totals

| | count |
|---|---:|
| review files read | 155 |
| **owed records found** | **96** |
| of them OPEN | 82 |
| of them CLOSED | 14 |
| requested, no sentence depends on it | 2 (2 open, 0 closed) |
| not a record | 0 |
| **all rows** | **98** |


### The owed records, by kind of record

| type | count |
|---|---:|
| `new` | 74 |
| `amend` | 9 |
| `conflict` | 3 |
| `conditional` | 3 |
| `ambiguous` | 7 |

### What the owed sentences currently rest on

| basis | count |
|---|---:|
| note | 75 |
| nothing | 16 |
| removed | 4 |
| lead | 1 |

### Whose judgement the `type` is

| | rows |
|---|---:|
| the review itself states the remedy's kind | 89 |
| inferred by an extracting or settling pass | 9 |
| not stated | 0 |

The three note audits of chapter 9 and the records-against-sources reviews of
chapters 9, 10 and 11 do not use SCHEMA's kind 1/2/3 vocabulary, so the sort
into promotable and unpromotable on those rows is a reading of them rather than
their own words. Those rows are marked `inferred` and should be re-sorted by
anyone who disagrees.

## By chapter

| chapter | owed | open | closed | requested | not a record |
|---|---:|---:|---:|---:|---:|
| 01 foundations | 10 | 10 | 0 | 0 | 0 |
| 03 plants, fungi and protists | 15 | 15 | 0 | 1 | 0 |
| 04 the technology arc | 10 | 10 | 0 | 0 | 0 |
| 05 long reads | 19 | 19 | 0 | 0 | 0 |
| 06 cancer | 16 | 2 | 14 | 0 | 0 |
| 07 neuro and Mendelian | 6 | 6 | 0 | 0 | 0 |
| 08 single cells and space | 13 | 13 | 0 | 0 | 0 |
| 09 annotations and catalogues | 7 | 7 | 0 | 1 | 0 |
| **total** | **96** | **82** | **14** | **2** | **0** |

## How closure was checked

A row is **CLOSED** only where a `claim:` field in `research/*.yml` now states
the owed fact, and every closed row names the closing record and quotes the
clause of its claim that carries it. A fact still sitting in a `note:` is not
closed, which is the whole reason this register exists.

Three things were checked rather than assumed, each because assuming it has
produced a wrong verdict in this project before. A promotion lands as a **new
id**, so where the named record's own claim lacked the fact, every record on the
same bibkey was checked. An `Amended`/`PROMOTED` marker inside a note is a lead
and not a verdict: one record carries such a marker and still says the thing a
review asked to have removed. And a claim was read whole, never truncated.

File modification times were used for orientation only. All twelve
`fable-read-2026-12-12.md` close reads were written between 22:07 and 22:20 on
2026-12-12. Of the twelve research files, only `06-cancer.yml` (23:22) was
written after its own chapter's close read, and only chapters 2, 6 and 12 have
grown since the 2026-12-12 ledger, by 18, 14 and 9 records -- the +41 that takes
3,401 to the 3,442 records in the files now. Two chapters were edited on
2026-12-18, the day this register was built: `chapters/02-animals.qmd`, now
14,656 words against the 7,662 its ledger records, because its two drafts were
merged, and `chapters/05-long-reads.qmd`, now 7,703 words.

Three byline blocks and nine chapter 7 correction blocks under
`research/reviews/` have no `.merged` sibling, which would normally mean drafted
and unmerged work. Every record id in all twelve is present in `research/*.yml`,
so the missing marker is bookkeeping and no row is open for want of a merge.


---

## Chapter 01 -- foundations

10 owed (10 open, 0 closed), 0 requested, 0 not a record.

### Owed, open first, then by how load-bearing the unsupported sentence is

#### 01-01 · OPEN · new · stands on note

- **Records**: FND-191
- **Site**: `chapters/01-foundations.qmd:438-446`, "That is the strongest negative result in this chapter, and it bears on every"
- **The record must state**: That the Fleiss kappa of 0.113 and the 47.7 per cent were measured over two samples, one of them an induced pluripotent line.
- **Load-bearing**: high -- the close read notes the chapter calls this "the strongest negative result in this chapter" and gives it book-wide reach
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:11`
- **The review says**: “FND-191: the sample count (two samples) behind the Fleiss kappa and the 47.7 per cent. Kind 1.”
- **Status**: 01-foundations.yml written 17:35, the close read 22:07; FND-191's denominator still sits in its note ("over two samples, one induced pluripotent")

#### 01-02 · OPEN · new · stands on note

- **Records**: FND-278
- **Site**: `chapters/01-foundations.qmd`, the polysome readout sentence, "A readout that avoids inhibiting decay at all"
- **The record must state**: That the transcriptome the polysome readout was quantified against was itself assembled from decay-inhibited HeLa data.
- **Load-bearing**: high -- the close read says that until it exists "avoids inhibiting decay at all" says more than can be qualified
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:4` and `research/reviews/ch01/disclosures-audit-2026-12-12.md`
- **The review says**: “FND-278: the catalogue caveat ... Until it exists, "avoids inhibiting decay at all" says more than can be qualified. Already reported by the disclosures audit; still open.”
- **Status**: the caveat is still inside FND-278's note ("the transcriptome the transcripts were quantified against"); the claim carries only the readout
- **Note**: raised twice: by the disclosures audit first and then by the close read

#### 01-03 · OPEN · new · stands on note

- **Records**: FND-301
- **Site**: `chapters/01-foundations.qmd:624-625`, "And dominant has no operational definition in that source."
- **The record must state**: That the source read gives no operational definition of "dominant", worded as what was and was not found on the lines read.
- **Load-bearing**: high -- the sentence is stated flatly inside the paragraph that carries the chapter's decomposition argument, behind that source's citation
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:25`
- **The review says**: “FND-301: the absence of an operational definition of "dominant". If the chapter is to keep the sentence, the claim should carry it, worded as what was and was not found on the lines read.”
- **Status**: FND-301's note records the absence; its claim does not. Verified at the chapter line, where the sentence stands behind @saberi2026transcriptomearchitecture

#### 01-04 · OPEN · new · stands on note

- **Records**: FND-316
- **Site**: `chapters/01-foundations.qmd`, the hexamer frequency sentence (75 per cent, under 3 per cent)
- **The record must state**: That the source does not state the denominator the 75 per cent and the under-3-per-cent hexamer frequencies were computed over.
- **Load-bearing**: medium -- the close read says the claim should say so "or the prose cannot" print the frequencies
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:28`
- **The review says**: “FND-316: the denominator of the 75 per cent and under-3-per-cent hexamer frequencies is not stated by the source, per the note; the claim should say so.”
- **Status**: FND-316's note says the chapter "must attribute the frequencies to this paper without a denominator or take them from FND-317"; the claim states the frequencies bare

#### 01-05 · OPEN · new · stands on note

- **Records**: FND-290
- **Site**: `chapters/01-foundations.qmd`, the 1,465 stable retained introns sentence
- **The record must state**: The retention threshold at which the 1,465 stable retained introns were called.
- **Load-bearing**: medium -- kind 1, a missing fact the close read lists second
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:9`
- **The review says**: “FND-290: the retention threshold the 1,465 stable retained introns were called at. Kind 1.”
- **Status**: FND-290's claim gives 1,465 in 922 of 11,381 expressed genes and no threshold

#### 01-06 · OPEN · new · stands on nothing

- **Records**: FND-008
- **Site**: `chapters/01-foundations.qmd`, "two reviews rather than two counts"
- **The record must state**: What kind of source FND-008's is: if it is a review the claim should say so, as FND-010's does.
- **Load-bearing**: medium -- the close read says the phrase "two reviews rather than two counts" is otherwise unlicensed
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:14`
- **The review says**: “FND-008: what kind of source it is. If it is a review the claim should say so, as FND-010's does, so that "two reviews rather than two counts" is licensed.”
- **Status**: FND-008 has an empty `note:` and a claim that does not describe the source

#### 01-07 · OPEN · new · stands on note

- **Records**: FND-293, FND-181, FND-016
- **Site**: `chapters/01-foundations.qmd`, the sentences citing `jacob2017intronretention`; this pass wrote "a second source" instead of "a review"
- **The record must state**: That `jacob2017intronretention` is a review, so the prose may call it one.
- **Load-bearing**: medium -- the close read says the prose "cannot write a review" for it and had to write "a second source" instead
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:17`
- **The review says**: “FND-293, FND-181, FND-016, and likewise FND-024 and FND-284: that the source is a review. The notes say so and no claim does, so the prose cannot write "a review"”
- **Status**: FND-293's and FND-181's notes say it is a review; FND-016's note is empty; no claim says it
- **Note**: the close read names five records across two sources; one claim per source would license all of them, so this is two rows rather than five

#### 01-08 · OPEN · new · stands on note

- **Records**: FND-024, FND-284
- **Site**: `chapters/01-foundations.qmd`, the sentences citing `garciamoreno2020asnmd`
- **The record must state**: That `garciamoreno2020asnmd` is a review, so the prose may call it one.
- **Load-bearing**: medium -- same finding as the row above, for the second source
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:17`
- **The review says**: “likewise FND-024 and FND-284: that the source is a review”
- **Status**: FND-284's note says "It is a review and must be cited as one"; FND-024's note is empty; neither claim says it

#### 01-09 · OPEN · conflict · stands on nothing

- **Records**: FND-293, FND-185
- **Site**: `chapters/01-foundations.qmd`, the two sets of Clk figures (325 and 2,822 against "about a tenth of roughly 3,000")
- **The record must state**: Whether the review's "about a tenth of roughly 3,000" is its summary of the primary's 325 and 2,822, anchored to the line where it cites that work.
- **Load-bearing**: medium -- the close read says that only then "can the chapter print one of them"
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:21`
- **The review says**: “FND-293 against FND-185: the relation between the two sets of Clk figures ... Then the chapter can print one of them.”
- **Status**: FND-185's note records the review's framing and says "the chapter should not state both framings as two results"; no claim states the relation

#### 01-10 · OPEN · amend · stands on note

- **Records**: FND-190
- **Site**: `chapters/01-foundations.qmd`, the stabilised-ratio benchmark sentence
- **The record must state**: An anchor for "the same cell line" and "technical replicates", which a records review found on a line other than the one cited.
- **Load-bearing**: low -- the close read lists it last; a records review already found the anchor wrong
- **Raised in**: `research/reviews/ch01/fable-read-2026-12-12.md:31`
- **The review says**: “FND-190: the anchor for "the same cell line" and "technical replicates", which a records review found on a line other than the cited one.”
- **Status**: FND-190's note still says "the cell line and replicate count behind the claim are not on the cited line"


---

## Chapter 03 -- plants, fungi and protists

15 owed (15 open, 0 closed), 1 requested, 0 not a record.

### Owed, open first, then by how load-bearing the unsupported sentence is

#### 03-01 · OPEN · new · stands on note

- **Records**: none (PFO-495 and PFO-496 are the model)
- **Site**: `chapters/03-plants-fungi-other.qmd`, the sentences treating FLM as independent work; site not stated per overlap
- **The record must state**: What the two author lists share for the FLM work of Schmid, Pose and Ahn, stated in the book’s own voice as PFO-495 and PFO-496 do.
- **Load-bearing**: high -- the close read calls FLM, HAB1 and SR45 "the chapter’s best functional cases" and says each "lean on one or two laboratories"
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:51`
- **The review says**: “Byline records for each overlap in item 1 above, of the kind PFO-495 and PFO-496 already are”
- **Status**: 03-plants-fungi-other.yml was last written 2026-12-05, a week before this close read, and no PFO claim states these relations
- **Note**: one of eight overlaps bundled into item 1 of the close read; expanded per the register’s counting unit

#### 03-02 · OPEN · new · stands on note

- **Records**: none (PFO-495 and PFO-496 are the model)
- **Site**: `chapters/03-plants-fungi-other.qmd`, the sentences treating SR45 as independent work; site not stated per overlap
- **The record must state**: What the two author lists share for the SR45 work of Zhang, and the reuse of the isoform-only lines, which the close read calls a fact in the 2025 paper, stated in the book’s own voice as PFO-495 and PFO-496 do.
- **Load-bearing**: high -- the close read calls FLM, HAB1 and SR45 "the chapter’s best functional cases" and says each "lean on one or two laboratories"
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:51`
- **The review says**: “Byline records for each overlap in item 1 above, of the kind PFO-495 and PFO-496 already are”
- **Status**: 03-plants-fungi-other.yml was last written 2026-12-05, a week before this close read, and no PFO claim states these relations
- **Note**: one of eight overlaps bundled into item 1 of the close read; expanded per the register’s counting unit

#### 03-03 · OPEN · new · stands on note

- **Records**: none (PFO-495 and PFO-496 are the model)
- **Site**: `chapters/03-plants-fungi-other.qmd`, the sentences treating HAB1 as independent work; site not stated per overlap
- **The record must state**: What the two author lists share for the HAB1 paired publication, which the close read says is checkable from the two papers, stated in the book’s own voice as PFO-495 and PFO-496 do.
- **Load-bearing**: high -- the close read calls FLM, HAB1 and SR45 "the chapter’s best functional cases" and says each "lean on one or two laboratories"
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:51`
- **The review says**: “Byline records for each overlap in item 1 above, of the kind PFO-495 and PFO-496 already are”
- **Status**: 03-plants-fungi-other.yml was last written 2026-12-05, a week before this close read, and no PFO claim states these relations
- **Note**: one of eight overlaps bundled into item 1 of the close read; expanded per the register’s counting unit

#### 03-04 · OPEN · new · stands on note

- **Records**: none (PFO-495 and PFO-496 are the model)
- **Site**: `chapters/03-plants-fungi-other.qmd`, the sentences treating Roy as independent work; site not stated per overlap
- **The record must state**: What the two author lists share for Roy across four sources, stated in the book’s own voice as PFO-495 and PFO-496 do.
- **Load-bearing**: medium -- one of eight overlaps the close read lists as asserted nowhere but in notes
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:51`
- **The review says**: “Byline records for each overlap in item 1 above, of the kind PFO-495 and PFO-496 already are”
- **Status**: 03-plants-fungi-other.yml was last written 2026-12-05, a week before this close read, and no PFO claim states these relations
- **Note**: one of eight overlaps bundled into item 1 of the close read; expanded per the register’s counting unit

#### 03-05 · OPEN · new · stands on note

- **Records**: none (PFO-495 and PFO-496 are the model)
- **Site**: `chapters/03-plants-fungi-other.qmd`, the sentences treating Paramecium as independent work; site not stated per overlap
- **The record must state**: What the two author lists share for Paramecium 2008 against 2017, stated in the book’s own voice as PFO-495 and PFO-496 do.
- **Load-bearing**: medium -- one of eight overlaps the close read lists as asserted nowhere but in notes
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:51`
- **The review says**: “Byline records for each overlap in item 1 above, of the kind PFO-495 and PFO-496 already are”
- **Status**: 03-plants-fungi-other.yml was last written 2026-12-05, a week before this close read, and no PFO claim states these relations
- **Note**: one of eight overlaps bundled into item 1 of the close read; expanded per the register’s counting unit

#### 03-06 · OPEN · new · stands on note

- **Records**: none (PFO-495 and PFO-496 are the model)
- **Site**: `chapters/03-plants-fungi-other.qmd`, the sentences treating Sieber/Gruetzmann as independent work; site not stated per overlap
- **The record must state**: What the two author lists share for Sieber against Gruetzmann, stated in the book’s own voice as PFO-495 and PFO-496 do.
- **Load-bearing**: medium -- one of eight overlaps the close read lists as asserted nowhere but in notes
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:51`
- **The review says**: “Byline records for each overlap in item 1 above, of the kind PFO-495 and PFO-496 already are”
- **Status**: 03-plants-fungi-other.yml was last written 2026-12-05, a week before this close read, and no PFO claim states these relations
- **Note**: one of eight overlaps bundled into item 1 of the close read; expanded per the register’s counting unit

#### 03-07 · OPEN · new · stands on note

- **Records**: none (PFO-495 and PFO-496 are the model)
- **Site**: `chapters/03-plants-fungi-other.qmd`, the sentences treating plant immunity as independent work; site not stated per overlap
- **The record must state**: What the two author lists share for the 2014 plant-immunity review against the RCT1 paper, stated in the book’s own voice as PFO-495 and PFO-496 do.
- **Load-bearing**: medium -- one of eight overlaps the close read lists as asserted nowhere but in notes
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:51`
- **The review says**: “Byline records for each overlap in item 1 above, of the kind PFO-495 and PFO-496 already are”
- **Status**: 03-plants-fungi-other.yml was last written 2026-12-05, a week before this close read, and no PFO claim states these relations
- **Note**: one of eight overlaps bundled into item 1 of the close read; expanded per the register’s counting unit

#### 03-08 · OPEN · new · stands on note

- **Records**: none (PFO-495 and PFO-496 are the model)
- **Site**: `chapters/03-plants-fungi-other.qmd`, the sentences treating Giardia as independent work; site not stated per overlap
- **The record must state**: What the two author lists share for the 2011 against the 2021 Giardia paper, whose earlier result PFO-449 note calls the laboratory’s own, stated in the book’s own voice as PFO-495 and PFO-496 do.
- **Load-bearing**: medium -- one of eight overlaps the close read lists as asserted nowhere but in notes
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:51`
- **The review says**: “Byline records for each overlap in item 1 above, of the kind PFO-495 and PFO-496 already are”
- **Status**: 03-plants-fungi-other.yml was last written 2026-12-05, a week before this close read, and no PFO claim states these relations
- **Note**: one of eight overlaps bundled into item 1 of the close read; expanded per the register’s counting unit

#### 03-09 · OPEN · new · stands on note

- **Records**: PFO-180
- **Site**: `chapters/03-plants-fungi-other.qmd`, the CPK28 sentence, which can now say only "a single shared promoter"
- **The record must state**: That the CPK28 constructs were expressed under the gene’s own promoter.
- **Load-bearing**: medium -- the close read says the prose "can now say only" the weaker phrase
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:59`
- **The review says**: “CPK28 constructs under the gene's own promoter (PFO-180 note). The prose can now say only "a single shared promoter".”
- **Status**: PFO-180's claim states only that the two transcripts were put back separately

#### 03-10 · OPEN · new · stands on note

- **Records**: PFO-498
- **Site**: `chapters/03-plants-fungi-other.qmd`, the 2011 Giardia mechanism sentence; the claim says "presented evidence"
- **The record must state**: The 2011 Giardia paper’s own hedge on mechanism, which its abstract states and only PFO-498’s note carries.
- **Load-bearing**: medium -- the close read pairs it with the byline item as a hedge the prose cannot reproduce
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:61`
- **The review says**: “The 2011 Giardia paper's hedge on mechanism (PFO-498 note): the claim says "presented evidence"; the abstract's own hedge is note-only.”
- **Status**: PFO-498's claim reports the 777-kilobase separation and the organism, with no hedge

#### 03-11 · OPEN · conditional · stands on removed

- **Records**: PFO-253
- **Site**: `chapters/03-plants-fungi-other.qmd:1513`, the apicomplexan retention percentages (70.22 per cent, 44.33 per cent); the clause removed in edit 25
- **The record must state**: The expressed-gene denominators the apicomplexan retention percentages were computed over.
- **Load-bearing**: medium -- the close read says the removed clause "can return when a claim holds them"
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:63`
- **The review says**: “Expressed-gene denominators for the apicomplexan retention percentages (PFO-253). The clause removed in edit 25 can return when a claim holds them.”
- **Status**: PFO-253's claim gives the two percentages as a share of expressed genes without the counts

#### 03-13 · OPEN · amend · stands on nothing

- **Records**: PFO-029, PFO-275
- **Site**: `chapters/03-plants-fungi-other.qmd`, the ciliate and diatom clade statements (item 2 of the close read)
- **The record must state**: A narrower claim for each, so a later writer is not handed the clade statement.
- **Load-bearing**: medium -- the close read’s stated purpose is to stop a later writer inheriting an over-wide claim
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:67`
- **The review says**: “A narrower claim for PFO-029 and PFO-275 (item 2 above), so a later writer is not handed the clade statement.”
- **Status**: PFO-029 still reads "Ciliates run eukaryotic splicing close to its physical minimum" and PFO-275 generalises from one diatom

#### 03-14 · OPEN · ambiguous · stands on nothing · **ambiguous**

- **Records**: ANM-117
- **Site**: `chapters/03-plants-fungi-other.qmd:121-122`, "The survey used here is the first of the three studies they cite for that kind of evidence"
- **The record must state**: The reciprocal chapter 2 pointer for the ANM-117 clause.
- **Load-bearing**: medium -- the chapter 3 sentence is live and cites the same bibkey as ANM-117, so whether a further record is owed turns on which file must carry the pointer
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:69`
- **The review says**: “The reciprocal chapter 2 pointer for the ANM-117 clause.”
- **Status**: ANM-117 exists on `graubove2018exonskipping` and states the citation relation; the chapter 3 sentence at :121-122 may already rest on it, so the close read’s request is ambiguous as written
- **Note**: ambiguous: ANM-117 may already license the chapter 3 sentence, since a record may legitimately be cited from another chapter’s file

#### 03-15 · OPEN · new · stands on note

- **Records**: PFO-466
- **Site**: `chapters/03-plants-fungi-other.qmd:1660`, "families and 175 genomes"
- **The record must state**: That the 175 genomes are those in which introners were found, not the genomes searched.
- **Load-bearing**: medium -- carried over from earlier reviews and still open at this close read
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:70`
- **The review says**: “Carried over from the earlier reviews and still open: that the 175 genomes in sec-introners are those in which introners were found (PFO-466 note)”
- **Status**: PFO-466's claim says a systematic search "across available eukaryotic genomes identified 27,563 introns", with no scope on the 175

#### 03-16 · OPEN · new · stands on note

- **Records**: PFO-236
- **Site**: `chapters/03-plants-fungi-other.qmd:1306-1313`, "The intron content of fungi spans about fortyfold"
- **The record must state**: That the fortyfold span is a compilation across sources rather than one measurement.
- **Load-bearing**: medium -- carried over from earlier reviews and still open at this close read
- **Raised in**: `research/reviews/ch03/fable-read-2026-12-12.md:70`
- **The review says**: “that the fortyfold span is a compilation (PFO-236 note)”
- **Status**: PFO-236's claim prints the span with three named species and does not say it is compiled


### Requested, with no sentence in the book depending on it

Promotable facts a review identified where no prose site was named. Listed so they are not lost; not counted among the owed records.

| id | records | what the record would state | type | status | raised in |
|---|---|---|---|---|---|
| 03-12 | none | That Giardia lamblia and Giardia intestinalis are one species, if the corpus holds a line for it. | `ambiguous` | OPEN | `research/reviews/ch03/fable-read-2026-12-12.md:65` |

---

## Chapter 04 -- the technology arc

10 owed (10 open, 0 closed), 0 requested, 0 not a record.

### Owed, open first, then by how load-bearing the unsupported sentence is

#### 04-01 · OPEN · new · stands on note

- **Records**: TECH-246, TECH-247
- **Site**: `chapters/04-technology-arc.qmd:843-848`, "A rank-based alternative gave 0.000 to 0.010"
- **The record must state**: That the rank-based alternative is these authors’ own method.
- **Load-bearing**: high -- the close read says "Until it exists the chapter cannot disclose it"
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:91`
- **The review says**: “TECH-246 / TECH-247, gelfond2011rankchange: that the rank-based alternative is these authors' own method. Until it exists the chapter cannot disclose it.”
- **Status**: 04-technology-arc.yml written 17:51, the close read 22:08; neither claim says whose method the rank-based alternative is

#### 04-02 · OPEN · new · stands on nothing

- **Records**: TECH-243, TECH-244
- **Site**: `chapters/04-technology-arc.qmd:858`, "The probe-level procedure placed two confirmed exons in its top ten"
- **The record must state**: That the probe-level procedure is these authors’ own.
- **Load-bearing**: high -- the close read says "The chapter already says so", so the prose is ahead of the record
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:96`
- **The review says**: “TECH-243 / TECH-244, laajala2009probelevel: that the probe-level procedure is these authors' own. The chapter already says so.”
- **Status**: neither TECH-243 nor TECH-244 states the ownership; the chapter states it unsupported

#### 04-03 · OPEN · new · stands on nothing

- **Records**: TECH-210
- **Site**: `chapters/04-technology-arc.qmd`, the 84.9 per cent sensitivity sentence
- **The record must state**: That the method reaching 84.9 per cent sensitivity is the assessing authors’ own.
- **Load-bearing**: high -- the close read says the chapter already says so "behind a citation", which is the defect the project rules on
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:96`
- **The review says**: “TECH-210, wong2008splicingpatterns: that the method reaching 84.9 per cent sensitivity is the assessing authors' own. The chapter already says so, behind a citation.”
- **Status**: TECH-210's claim reports the sensitivity and specificity with no owner

#### 04-08 · OPEN · new · stands on note

- **Records**: TECH-102
- **Site**: `chapters/04-technology-arc.qmd`, the hexon result, which the chapter applies the thickness and 80-pair figures to
- **The record must state**: That the thickness and 80-pair figures were measured on phage transfer and ribosomal RNA genes, not on adenovirus.
- **Load-bearing**: high -- the close read says "The chapter applies them to the hexon result without that scope"
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:115`
- **The review says**: “TECH-102, wu1975gene32staining: that the thickness and 80-pair figures were measured on phage transfer and ribosomal RNA genes, not on adenovirus. The chapter applies them to the hexon result without that scope.”
- **Status**: TECH-102's claim gives 8.5 and 3.5 nanometres with no material named

#### 04-09 · OPEN · new · stands on note

- **Records**: TECH-153
- **Site**: `chapters/04-technology-arc.qmd`, the seven-of-fifteen sentence
- **The record must state**: That the 15 variants were pre-selected from 208 patients across 117 genes, so seven of fifteen is not a rate over variants in general.
- **Load-bearing**: high -- without it the chapter prints a confirmation rate inside a predicted-positive set as a general rate
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:118`
- **The review says**: “TECH-153, rodriguezmunoz2022functionalassays: that the 15 variants were pre-selected from 208 patients across 117 genes, so seven of fifteen is not a rate over variants in general.”
- **Status**: TECH-153's claim says "of 15 non-canonical splice-site variants, one from each of 15 patients" and gives no selection

#### 04-04 · OPEN · conditional · stands on removed

- **Records**: TECH-289
- **Site**: `chapters/04-technology-arc.qmd`, the assembly-step benchmark sentence, where "independent" was removed
- **The record must state**: What the byline of `hayer2015benchmark` shares with `trapnell2010transcript`.
- **Load-bearing**: medium -- owed only if the word "independent" is wanted back
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:99`
- **The review says**: “TECH-289, hayer2015benchmark: a byline record against trapnell2010transcript, if "independent" is wanted back.”
- **Status**: TECH-289's claim still opens "An independent benchmark", and no claim compares the two bylines

#### 04-05 · OPEN · new · stands on note

- **Records**: TECH-121, TECH-122
- **Site**: `chapters/04-technology-arc.qmd`, the removed sentence about one basic pathway and differing component specificity
- **The record must state**: The abstract’s own conclusion that the two systems share one basic pathway and differ in the specificity of components.
- **Load-bearing**: medium -- the close read removed the sentence and says "the chapter is better with it"
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:101`
- **The review says**: “TECH-121 / TECH-122, ruskin1986branchpoints: the abstract's own conclusion that the two systems share one basic pathway and differ in the specificity of components. It was in the prose and is in three notes; I removed the sentence.”
- **Status**: it sits in three notes and in neither claim

#### 04-06 · OPEN · new · stands on removed

- **Records**: TECH-161
- **Site**: `chapters/04-technology-arc.qmd`, the near-independence remark; "methods section" and "a modelling remark rather than a result" were both removed
- **The record must state**: Where in the paper the near-independence remark sits, that it motivates a fitting strategy, and that its three citations resolve mostly to the same authors’ earlier papers.
- **Load-bearing**: medium -- the close read says the removed phrases bounded how far the remark contradicts the linkage result
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:106`
- **The review says**: “TECH-161, emerick2007correlations: where in the paper the near-independence remark sits and that it motivates a fitting strategy.”
- **Status**: TECH-161's claim reports the remark as the authors’ note with no location and no citation analysis

#### 04-07 · OPEN · new · stands on removed

- **Records**: TECH-252, TECH-249
- **Site**: `chapters/04-technology-arc.qmd`, the removed sentence about no detection of shifted splice sites
- **The record must state**: That the paper demonstrates no detection of shifted splice sites.
- **Load-bearing**: medium -- the close read says TECH-249 "covers the validation’s scope but not this"
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:112`
- **The review says**: “TECH-252, clark2007tissuespecific: that the paper demonstrates no detection of shifted splice sites. Removed from the prose; TECH-249 covers the validation's scope but not this.”
- **Status**: TECH-252's claim states the probe-design limit, not the absence of detection

#### 04-10 · OPEN · new · stands on nothing

- **Records**: TECH-198
- **Site**: `chapters/04-technology-arc.qmd`, the clustering-systems sentence, which now says where the evidence stops
- **The record must state**: Whether the seven authors built either of the two systems compared.
- **Load-bearing**: medium -- still open from the byline pass; the close read says the prose now states only where the evidence stops
- **Raised in**: `research/reviews/ch04/fable-read-2026-12-12.md:121`
- **The review says**: “TECH-198, miller1999clusteringapproach: still open from the byline pass. No document read establishes that the seven authors built either of the two systems compared.”
- **Status**: TECH-198's claim says "The source does not say whether the two projects drew on identical input"
- **Note**: raised twice: by the chapter 4 byline pass and again by this close read


---

## Chapter 05 -- long reads

19 owed (19 open, 0 closed), 0 requested, 0 not a record.

### Owed, open first, then by how load-bearing the unsupported sentence is

#### 05-01 · OPEN · new · stands on note

- **Records**: LR-059
- **Site**: `chapters/05-long-reads.qmd:419`, "Depleting ribosomal RNA instead changes which transcripts exist in the data", sitting inside a nanopore direct-RNA section
- **The record must state**: That these are short-read Illumina libraries and that the two enrichment arms are different individuals rather than split samples.
- **Load-bearing**: high -- the close read calls it "the worst remaining item" in the chapter
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:210`
- **The review says**: “The note says these are short-read Illumina libraries from different individuals. The sentence sits in a nanopore direct-RNA section, so a reader will take it for long-read data. This is the worst remaining item. The fix needs a record.”
- **Status**: LR-059’s claim gives the blood-library result; the platform and the two arms are in its note only. Verified at :419, where the sentence follows two nanopore direct-RNA sentences with no platform qualifier

#### 05-02 · OPEN · new · stands on note

- **Records**: LR-041
- **Site**: `chapters/05-long-reads.qmd`, @sec-internal-priming, the 60 and 17 per cent capture figures
- **The record must state**: What the assay is (bead capture of fragmented RNA) and what it was sequenced on.
- **Load-bearing**: high -- the close read withdrew its own rewrite here because no claim gives LR-041 a platform
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:211`
- **The review says**: “LR-041 | What the assay is (bead capture of fragmented RNA) and what it was sequenced on.”
- **Status**: LR-041’s claim gives the 3′-end bound with no platform

#### 05-03 · OPEN · new · stands on note

- **Records**: LR-042
- **Site**: `chapters/05-long-reads.qmd`, @sec-internal-priming, "Neither measurement is nanopore direct RNA"
- **The record must state**: The platform of the Arabidopsis measurement.
- **Load-bearing**: high -- the sentence that obeys the note’s rule is kept only because the rule is a prose rule and not a claim
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:212`
- **The review says**: “LR-042 | The platform.”
- **Status**: LR-042’s claim gives the Arabidopsis counts with no platform; the prose sentence rests on the note’s rule

#### 05-04 · OPEN · new · stands on note

- **Records**: LR-118
- **Site**: `chapters/05-long-reads.qmd`, @sec-identification, the annotation-dependence benchmark, "One assembler’s own authors"
- **The record must state**: Who ran the comparison, on what data (nanopore), and how the annotation was withheld (randomly subsampled).
- **Load-bearing**: high -- the close read says the sentence "is right to name the owner, so it stays, but it has no claim under it"
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:213`
- **The review says**: “LR-118 | Who ran the comparison, on what data, and how the annotation was withheld.”
- **Status**: LR-118’s claim gives the sensitivity fall with no owner, platform or withholding procedure

#### 05-08 · OPEN · new · stands on note

- **Records**: LR-093
- **Site**: `chapters/05-long-reads.qmd`, @sec-quantification, the FAM219A result
- **The record must state**: That the reads are simulated.
- **Load-bearing**: high -- the close read says "The prose does not say so", and a simulated result read as measured is the chapter’s own named hazard
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:217`
- **The review says**: “LR-093, LR-128 | That the reads are simulated.”
- **Status**: LR-093’s claim gives the mean absolute relative differences with no mention of simulation

#### 05-09 · OPEN · new · stands on note

- **Records**: LR-128
- **Site**: `chapters/05-long-reads.qmd`, @sec-identification, the depth result
- **The record must state**: That the reads are simulated.
- **Load-bearing**: high -- same finding, second record; the close read pairs them
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:217`
- **The review says**: “LR-093, LR-128 | That the reads are simulated.”
- **Status**: LR-128’s claim states the depth result as a general finding with no mention of simulation

#### 05-11 · OPEN · new · stands on note

- **Records**: LR-115
- **Site**: `chapters/05-long-reads.qmd`, @sec-identification, the collapsing-under-reports sentence, which "the prose states flat"
- **The record must state**: That the argument is the assembler’s authors’ own.
- **Load-bearing**: high -- the close read says "The prose states it flat" where the note says it is argued by an assembler’s authors
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:219`
- **The review says**: “LR-115 | That the argument is the assembler’s authors’ own.”
- **Status**: LR-115’s claim states the under-reporting as fact with no owner

#### 05-12 · OPEN · new · stands on note

- **Records**: LR-110
- **Site**: `chapters/05-long-reads.qmd`, @sec-identification, the paralogue recovery figures, printed with no owner
- **The record must state**: That the evaluation is the method’s authors’ own, as a claim.
- **Load-bearing**: high -- the close read reverted its own rewrite for want of it and the disclosure callout calls all three records "an account of what it does"
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:220`
- **The review says**: “LR-110 | That the evaluation is the method’s authors’ own, as a claim.”
- **Status**: LR-110’s claim gives the recovery figures with no owner

#### 05-13 · OPEN · conflict · stands on note

- **Records**: LR-111, LR-128
- **Site**: `chapters/05-long-reads.qmd`, @sec-identification and @sec-quantification; the conflict is invisible in the chapter
- **The record must state**: A claim on each side naming the pipeline, so the conflict between a correction step and a classification among methods without one can be written.
- **Load-bearing**: high -- the close read says "The conflict is invisible in the chapter because the method names are note-only"
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:221`
- **The review says**: “LR-111, LR-128 | A claim on each side naming the pipeline, so the conflict can be written.”
- **Status**: neither claim names the pipeline

#### 05-16 · OPEN · amend · stands on note

- **Records**: LR-116, LR-144
- **Site**: `chapters/05-long-reads.qmd`, @sec-identification, "each position agrees to within ten base pairs"; the prose follows LR-144
- **The record must state**: LR-116’s claim must be narrowed to the sum of the start and end errors, which LR-144 establishes and LR-116 still contradicts.
- **Load-bearing**: high -- a live contradiction between two claims on one source, which the chapter inherits
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:224`
- **The review says**: “LR-116 | Its claim still says each position agrees to within ten base pairs. LR-144 corrects it and the prose follows LR-144.”
- **Status**: LR-116’s claim still reads "when each position agrees to within a default of ten base pairs", and its own note carries a "RECOMMENDED AMENDMENT, not applied by that pass"

#### 05-05 · OPEN · new · stands on note

- **Records**: LR-055
- **Site**: `chapters/05-long-reads.qmd`, @sec-artifacts, replaced by the claim’s own arithmetic (seven of thirteen leaves six)
- **The record must state**: That the same study confirmed other junctions as genuine.
- **Load-bearing**: medium -- the close read removed the note-only sentence and substituted arithmetic
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:214`
- **The review says**: “LR-055 | That the same study confirmed other junctions as genuine.”
- **Status**: LR-055’s claim says seven of thirteen were artefacts and says nothing about confirmations

#### 05-06 · OPEN · new · stands on note

- **Records**: LR-080
- **Site**: `chapters/05-long-reads.qmd`, @sec-platforms, the 93.5 per cent figure; the third item of "different RNA, different metric and different basecaller" was removed
- **The record must state**: The basecaller and model behind the 93.5 per cent.
- **Load-bearing**: medium -- the close read deleted a clause of the chapter’s own comparison for want of it
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:215`
- **The review says**: “LR-080 | The basecaller and model behind the 93.5 per cent.”
- **Status**: LR-080’s claim gives 93.5 against 92.1 per cent and names no basecaller

#### 05-07 · OPEN · new · stands on note

- **Records**: LR-073
- **Site**: `chapters/05-long-reads.qmd`, @sec-platforms, the duplex figure
- **The record must state**: That the amplicon run is DNA.
- **Load-bearing**: medium -- the close read lists it among the facts a reader needs to read the figure correctly
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:216`
- **The review says**: “LR-073 | That the amplicon run is DNA.”
- **Status**: LR-073’s claim gives the duplex share and Q score with no material

#### 05-10 · OPEN · new · stands on note

- **Records**: LR-085
- **Site**: `chapters/05-long-reads.qmd`, @sec-quantification, the 5,469 of 21,456 mapping-quality figure
- **The record must state**: The primary for the 5,469 of 21,456 figure, which this preprint reports as another group’s benchmark.
- **Load-bearing**: medium -- the close read says "The primary has not been read"
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:218`
- **The review says**: “LR-085 | The primary for the 5,469 of 21,456 figure.”
- **Status**: LR-085’s claim describes the filter policies and does not attribute the figure

#### 05-14 · OPEN · new · stands on note

- **Records**: LR-047
- **Site**: `chapters/05-long-reads.qmd`, @sec-ends-evidence, the 80 and 32 per cent figures
- **The record must state**: The cell line and chemistry behind the 80 and 32 per cent.
- **Load-bearing**: medium -- the close read restored the claim’s own condition and still wants the line and chemistry
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:222`
- **The review says**: “LR-047 | The cell line and chemistry behind the 80 and 32 per cent.”
- **Status**: LR-047’s claim carries the re-annotation condition and neither a line nor a chemistry

#### 05-17 · OPEN · new · stands on nothing

- **Records**: LR-008
- **Site**: `chapters/05-long-reads.qmd`, @sec-direct-rna, "Tail length ... had been measured per gene"
- **The record must state**: That tail length had been measured per gene; LR-008 is adjacent and not the same statement.
- **Load-bearing**: medium -- the close read lists it under "Found and deliberately not changed" as a sentence with no record at all
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:140`
- **The review says**: “@sec-direct-rna. "Tail length ... had been measured per gene" has no record. LR-008 is adjacent and not the same statement.”
- **Status**: no LR claim makes the per-gene statement
- **Note**: in the close read’s section 2 and not in its own "Records owed" table

#### 05-18 · OPEN · ambiguous · stands on note · **ambiguous**

- **Records**: SCS-031
- **Site**: `chapters/05-long-reads.qmd`, @sec-sc-chemistry, "says nothing about whose cells gave the other"
- **The record must state**: The absence the sentence states, which is taken from SCS-031’s note.
- **Load-bearing**: medium -- an absence taken from a note; whether it can be a claim at all depends on whether a line states it
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:143`
- **The review says**: “@sec-sc-chemistry. "says nothing about whose cells gave the other" is an absence taken from SCS-031's note.”
- **Status**: SCS-031’s claim gives the two gene counts and the authors’ statement, not the absence
- **Note**: in the close read’s section 2 only; may be SCHEMA kind 3, the project’s own reading of what the source omits

#### 05-19 · OPEN · ambiguous · stands on nothing · **ambiguous**

- **Records**: CAT-491
- **Site**: `chapters/05-long-reads.qmd`, the opening callout, which says the chapter is written from one research file apart from @sec-sc-chemistry
- **The record must state**: Either a corrected callout or a record in chapter 5’s own file for the control-design sentence in @sec-quantification, which rests on CAT-491 in the catalogues file.
- **Load-bearing**: medium -- the callout makes a statement about the chapter’s own evidence base that the chapter contradicts
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:146`
- **The review says**: “Opening callout. It says the chapter is written from one file apart from @sec-sc-chemistry. The control-design sentence in @sec-quantification rests on CAT-491 in the catalogues file.”
- **Status**: CAT-491 exists and is cited; what is wrong is the callout’s count of its own sources, which may be a prose fix rather than a record
- **Note**: in the close read’s section 2 only; listed because the register must not drop an ambiguous case

#### 05-15 · OPEN · new · stands on note

- **Records**: LR-060
- **Site**: `chapters/05-long-reads.qmd`, @sec-platforms, the paired-read comparison
- **The record must state**: The nanopore chemistry, which the note says is in a supplement.
- **Load-bearing**: low -- the close read lists it among the platform figures still missing a chemistry
- **Raised in**: `research/reviews/ch05/fable-read-2026-12-12.md:223`
- **The review says**: “LR-060 | The nanopore chemistry, which the note says is in a supplement.”
- **Status**: LR-060’s claim gives the quarter-disagreement with no chemistry


---

## Chapter 06 -- cancer

16 owed (2 open, 14 closed), 0 requested, 0 not a record.

### Owed, open first, then by how load-bearing the unsupported sentence is

#### 06-01 · OPEN · new · stands on note

- **Records**: CAN-123
- **Site**: `chapters/06-cancer.qmd`, the Delta133p53 sentences; the isoform arises from an alternative promoter inside intron 4
- **The record must state**: That Delta133p53 arises from an alternative promoter inside intron 4 rather than from an alternative splice, so the chapter can classify the case correctly.
- **Load-bearing**: medium -- carried as still owed from `APPLIED-2026-12-12.md` and not addressed by the close read
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:182` and `research/reviews/ch06/APPLIED-2026-12-12.md:214`
- **The review says**: “Still owed from APPLIED-2026-12-12.md, none of them addressed here and none of them newly writable”
- **Status**: CAN-123’s own note ends "NOT PROMOTED 2026-12-12", while every other chapter 6 item was promoted that night
- **Note**: raised twice: by APPLIED-2026-12-12.md and again by the close read

#### 06-10 · OPEN · new · stands on note

- **Records**: CAN-508
- **Site**: `chapters/06-cancer.qmd`, "the handful of patients for whom the blot is shown"
- **The record must state**: That the RBM39 blot is shown for two patients.
- **Load-bearing**: medium -- the chapter prints a vague quantity where the note holds the number
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:249`
- **The review says**: “CAN-508, that the RBM39 blot is shown for two patients. Note only”
- **Status**: OPEN: read in full, neither CAN-508’s claim nor CAN-523’s nor CAN-524’s says how many patients the blot is shown for; the records pass closed the splicing-shortfall half of this item and not this half

#### 06-02 · CLOSED · new · stands on note

- **Records**: CAN-508
- **Site**: `chapters/06-cancer.qmd`, the therapeutic closing, which can now say it of PRT543 only
- **The record must state**: That the splicing events induced in E7820 patients were about 80 per cent fewer than in cell lines.
- **Load-bearing**: high -- the close read calls it "the highest-value record owed in the file" and "load-bearing for the chapter’s conclusion"
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:224`
- **The review says**: “CAN-508, the splicing response in E7820 patients. The note records that splicing events induced in patients were about 80 per cent fewer than in cell lines”
- **Status**: CLOSED by CAN-523, which states what the E7820 trial measured against its own culture comparison, with CAN-524 for PRT543; both written by the chapter 6 records pass at 23:22, after the 22:14 close read

#### 06-04 · CLOSED · new · stands on note

- **Records**: CAN-120, CAN-121
- **Site**: `chapters/06-cancer.qmd`, the CD44 series
- **The record must state**: That the three rat CD44 papers are one laboratory.
- **Load-bearing**: high -- the close read calls it "the single biggest unstated relationship left in the chapter"
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:237`
- **The review says**: “CAN-120 / CAN-121, the CD44 series authorship. Two notes already hold it”
- **Status**: CLOSED by CAN-137, whose claim states that the three rat CD44 papers "are not three separate bylines"

#### 06-08 · CLOSED · new · stands on note

- **Records**: CAN-505, CAN-507
- **Site**: `chapters/06-cancer.qmd`, the two trials the chapter puts side by side
- **The record must state**: The shared investigators behind the two trials.
- **Load-bearing**: high -- the close read groups it with the sentences a single claim would license, and the convergence carries the chapter’s closing
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:247`
- **The review says**: “CAN-505 / CAN-507, the shared investigators. Same.”
- **Status**: CLOSED by CAN-525, which prints the twenty-one-name and sixteen-name bylines and the four shared names

#### 06-11 · CLOSED · amend · stands on note

- **Records**: CAN-126
- **Site**: `chapters/06-cancer.qmd` and its case table, both of which followed the claim
- **The record must state**: The claim must stop asserting that the factor was left overexpressed, which the abstract does not state.
- **Load-bearing**: high -- the close read says "The record outruns its source, and nothing downstream can see it"
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:251`
- **The review says**: “CAN-126, whether the factor was left overexpressed. The note says the abstract does not state it; the claim asserts it”
- **Status**: CLOSED: CAN-126’s claim now ends "an effect that knocking down the short transcript on its own reversed", and its note records the 2026-12-12 correction

#### 06-03 · CLOSED · amend · stands on note

- **Records**: CAN-136
- **Site**: `chapters/06-cancer.qmd`, the pancreatic RAC1B sentence, weakened to "raising it"
- **The record must state**: The claim must stop asserting a rescue: the paper reports silencing in three lines and, separately, ectopic overexpression.
- **Load-bearing**: medium -- the close read says "The claim is the thing to correct"
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:233`
- **The review says**: “CAN-136, the pancreatic RAC1B perturbations. The claim says "putting RAC1B back in reduced their movement" while the note says there was no rescue experiment”
- **Status**: CLOSED: CAN-136’s claim now reads "silencing RAC1B ... while ectopic overexpression of it in Panc-1 cells blunted the motility TGF-beta induced there", and its note records the 2026-12-12 correction

#### 06-05 · CLOSED · new · stands on note

- **Records**: CAN-103
- **Site**: `chapters/06-cancer.qmd`, the MDM2-ALT1 sentences, which say "independent" in two places
- **The record must state**: That `comiskey2018mdm2alt1` and `huun2017mdm2variants` share no authors.
- **Load-bearing**: medium -- the close read says the chapter says "independent" in two places on a note’s authority
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:241`
- **The review says**: “CAN-103, the MDM2-ALT1 byline comparison. No shared authors between”
- **Status**: CLOSED by CAN-138, whose claim states that nothing joins the two MDM2 results through their authors

#### 06-06 · CLOSED · new · stands on note

- **Records**: CAN-203, CAN-205, CAN-213
- **Site**: `chapters/06-cancer.qmd`, three existing sentences about the four SR-protein papers
- **The record must state**: That the four SR-protein papers are one laboratory’s.
- **Load-bearing**: medium -- the close read says one claim "would license three existing sentences"
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:244`
- **The review says**: “CAN-203 / CAN-205 / CAN-213, the Krainer laboratory. One claim covering the four SR-protein papers would license three existing sentences.”
- **Status**: CLOSED by CAN-237 and CAN-238, which state the shared last author and that the SRSF6 byline sits wholly inside the pancreatic paper’s

#### 06-07 · CLOSED · new · stands on note

- **Records**: CAN-310, CAN-311
- **Site**: `chapters/06-cancer.qmd`, the two MaPSy results
- **The record must state**: The four shared authors and the shared platform.
- **Load-bearing**: medium -- the close read groups it with the sentences a single claim would license
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:246`
- **The review says**: “CAN-310 / CAN-311, the shared four authors and platform. Same.”
- **Status**: CLOSED by CAN-319, read from the 2018 paper’s own byline and its own reference entry for the 2017 paper

#### 06-09 · CLOSED · new · stands on note

- **Records**: CAN-408
- **Site**: `chapters/06-cancer.qmd`, the soluble PD-1 sentences
- **The record must state**: That the PD-1 work has no animal and no patient.
- **Load-bearing**: medium -- note-only, and an absence the chapter states
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:248`
- **The review says**: “CAN-408, that the PD-1 work has no animal and no patient. Note only.”
- **Status**: CLOSED by CAN-423, built from the paper’s own methods list and the authors’ own statement, so the absence is anchored in positive statements

#### 06-12 · CLOSED · new · stands on note

- **Records**: CAN-307
- **Site**: `chapters/06-cancer.qmd`, the DNA/RNA discordance sentence, stated flatly
- **The record must state**: That the discordance count is a lower bound because 57 variants could not be tested.
- **Load-bearing**: medium -- the chapter states a lower bound as a count
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:255`
- **The review says**: “CAN-307, the 57 untestable variants. The note says the DNA/RNA”
- **Status**: CLOSED by CAN-320, which quotes a disjoint span of the same L10 and adds the breakdown into 18, 30 and 9

#### 06-13 · CLOSED · new · stands on note

- **Records**: CAN-308
- **Site**: `chapters/06-cancer.qmd`, the MET exon 14 tumour result
- **The record must state**: That tumour growth was measured in HGF-humanised mice.
- **Load-bearing**: medium -- carried as still owed from `APPLIED-2026-12-12.md`
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:182`
- **The review says**: “Still owed from APPLIED-2026-12-12.md, none of them addressed here and none of them newly writable”
- **Status**: CLOSED by CAN-321 at L41, where the paper states both the mouse and its own reason for needing it

#### 06-14 · CLOSED · new · stands on note

- **Records**: CAN-313
- **Site**: `chapters/06-cancer.qmd`, the BRCA1 saturation-editing figures
- **The record must state**: That the assay reads out survival in HAP1 cells rather than splicing directly.
- **Load-bearing**: medium -- carried as still owed from `APPLIED-2026-12-12.md`
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:182`
- **The review says**: “Still owed from APPLIED-2026-12-12.md, none of them addressed here and none of them newly writable”
- **Status**: CLOSED by CAN-322, built from L17, L20 and L22

#### 06-15 · CLOSED · new · stands on note

- **Records**: CAN-317
- **Site**: `chapters/06-cancer.qmd`, the 15-of-17 TP53 minigene rate
- **The record must state**: That the 58 variants were nominated by SpliceAI first, so 15 of 17 is a confirmation rate inside a predicted-positive set.
- **Load-bearing**: medium -- carried as still owed from `APPLIED-2026-12-12.md`
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:182`
- **The review says**: “Still owed from APPLIED-2026-12-12.md, none of them addressed here and none of them newly writable”
- **Status**: CLOSED by CAN-323 at L20, which gives the 0.4 delta-score cut and the composition of the 58

#### 06-16 · CLOSED · amend · stands on note

- **Records**: CAN-116
- **Site**: `chapters/06-cancer.qmd`, the cyclin D1b transgenic line
- **The record must state**: The claim must stop calling the line independent, which a 2026-11-22 records review retracted.
- **Load-bearing**: medium -- carried as still owed from `APPLIED-2026-12-12.md`; an independence word the records had withdrawn
- **Raised in**: `research/reviews/ch06/fable-read-2026-12-12.md:182`
- **The review says**: “Still owed from APPLIED-2026-12-12.md, none of them addressed here and none of them newly writable”
- **Status**: CLOSED: CAN-116’s claim now opens "A transgenic line" and its note records that the amendment was applied 2026-12-12


---

## Chapter 07 -- neuro and Mendelian

6 owed (6 open, 0 closed), 0 requested, 0 not a record.

### Owed, open first, then by how load-bearing the unsupported sentence is

#### 07-01 · OPEN · new · stands on note

- **Records**: NEU-160, NEU-157
- **Site**: `chapters/07-neuro-mendelian.qmd`, the sentences treating the two TDP-43 cryptic-splicing results (three shared name strings) as separate work; site not stated per relation
- **The record must state**: What the author lists share for the two TDP-43 cryptic-splicing results (three shared name strings), anchored inside the documents as NEU-405 and NEU-408 do rather than taken from `source.authors`.
- **Load-bearing**: high -- the close read lists these as the chapter’s unanchored independence claims and names the UNC13A pair as the route that works
- **Raised in**: `research/reviews/ch07/fable-read-2026-12-12.md:321`
- **The review says**: “The byline overlaps, anchored. Five relations are asserted in notes and nowhere else”
- **Status**: 07-neuro-mendelian.yml was last written 2026-12-05, a week before this close read; none of these claims states the relation
- **Note**: one of five byline relations bundled into item 1 of the close read; expanded per the register’s counting unit

#### 07-02 · OPEN · new · stands on note

- **Records**: NEU-233, NEU-235, NEU-237
- **Site**: `chapters/07-neuro-mendelian.qmd`, the sentences treating the PRPF mouse-model papers against each other (Bujakowska and Bhattacharya) as separate work; site not stated per relation
- **The record must state**: What the author lists share for the PRPF mouse-model papers against each other (Bujakowska and Bhattacharya), anchored inside the documents as NEU-405 and NEU-408 do rather than taken from `source.authors`.
- **Load-bearing**: high -- the close read lists these as the chapter’s unanchored independence claims and names the UNC13A pair as the route that works
- **Raised in**: `research/reviews/ch07/fable-read-2026-12-12.md:321`
- **The review says**: “The byline overlaps, anchored. Five relations are asserted in notes and nowhere else”
- **Status**: 07-neuro-mendelian.yml was last written 2026-12-05, a week before this close read; none of these claims states the relation
- **Note**: one of five byline relations bundled into item 1 of the close read; expanded per the register’s counting unit

#### 07-04 · OPEN · new · stands on note

- **Records**: NEU-036, NEU-305, NEU-028
- **Site**: `chapters/07-neuro-mendelian.qmd`, the sentences treating SpliceAI2 against SpliceAI (four shared name strings, including first and last author) as separate work; site not stated per relation
- **The record must state**: What the author lists share for SpliceAI2 against SpliceAI (four shared name strings, including first and last author), anchored inside the documents as NEU-405 and NEU-408 do rather than taken from `source.authors`.
- **Load-bearing**: high -- the close read lists these as the chapter’s unanchored independence claims and names the UNC13A pair as the route that works
- **Raised in**: `research/reviews/ch07/fable-read-2026-12-12.md:321`
- **The review says**: “The byline overlaps, anchored. Five relations are asserted in notes and nowhere else”
- **Status**: 07-neuro-mendelian.yml was last written 2026-12-05, a week before this close read; none of these claims states the relation
- **Note**: one of five byline relations bundled into item 1 of the close read; expanded per the register’s counting unit

#### 07-06 · OPEN · conflict · stands on note

- **Records**: NEU-421, NEU-001
- **Site**: `chapters/07-neuro-mendelian.qmd`, the tau N-terminal figures: the review’s 54 per cent for the two-insert class against the long-read record’s under 3 per cent for 2N
- **The record must state**: A record stating the conflict between the tau review’s apportionment and the long-read N-terminal figures, rather than a choice between them.
- **Load-bearing**: high -- the close read says "SCHEMA.md says to record the conflict rather than pick a winner; the chapter states only one side"
- **Raised in**: `research/reviews/ch07/fable-read-2026-12-12.md:346`
- **The review says**: “NEU-421 against the long-read N-terminal figures. The tau review apportions 54 per cent of adult brain tau to the two-insert class where the chapter's long-read record puts the 2N isoforms under 3 per cent. NEU-001's note says the review's figures look transposed.”
- **Status**: both NEU-421 and NEU-001 exist as claims and neither states the conflict; NEU-001’s note carries the transposition reading

#### 07-03 · OPEN · new · stands on note

- **Records**: NEU-236
- **Site**: `chapters/07-neuro-mendelian.qmd`, the sentences treating the PRPF8 organoid paper against the other three (no shared author) as separate work; site not stated per relation
- **The record must state**: What the author lists share for the PRPF8 organoid paper against the other three (no shared author), anchored inside the documents as NEU-405 and NEU-408 do rather than taken from `source.authors`.
- **Load-bearing**: medium -- the close read lists these as the chapter’s unanchored independence claims and names the UNC13A pair as the route that works
- **Raised in**: `research/reviews/ch07/fable-read-2026-12-12.md:321`
- **The review says**: “The byline overlaps, anchored. Five relations are asserted in notes and nowhere else”
- **Status**: 07-neuro-mendelian.yml was last written 2026-12-05, a week before this close read; none of these claims states the relation
- **Note**: one of five byline relations bundled into item 1 of the close read; expanded per the register’s counting unit

#### 07-05 · OPEN · new · stands on note

- **Records**: NEU-116, NEU-117
- **Site**: `chapters/07-neuro-mendelian.qmd`, the sentences treating the two tau microtubule papers (three shared name strings, both abstract-only) as separate work; site not stated per relation
- **The record must state**: What the author lists share for the two tau microtubule papers (three shared name strings, both abstract-only), anchored inside the documents as NEU-405 and NEU-408 do rather than taken from `source.authors`.
- **Load-bearing**: medium -- the close read lists these as the chapter’s unanchored independence claims and names the UNC13A pair as the route that works
- **Raised in**: `research/reviews/ch07/fable-read-2026-12-12.md:321`
- **The review says**: “The byline overlaps, anchored. Five relations are asserted in notes and nowhere else”
- **Status**: 07-neuro-mendelian.yml was last written 2026-12-05, a week before this close read; none of these claims states the relation
- **Note**: one of five byline relations bundled into item 1 of the close read; expanded per the register’s counting unit


---

## Chapter 08 -- single cells and space

13 owed (13 open, 0 closed), 0 requested, 0 not a record.

### Owed, open first, then by how load-bearing the unsupported sentence is

#### 08-01 · OPEN · new · stands on note

- **Records**: SCS-331
- **Site**: `chapters/08-singlecell-spatial.qmd:577`, "and harmonised all the calls with movAPA"
- **The record must state**: That movAPA builds the benchmark’s reference sets and defines proximal and distal sites (L31 and L54 of `bi2026benchmarking`).
- **Load-bearing**: high -- the close read says this "is what would let the chapter say every figure from that benchmark passes through the tool", and names `sec-apa-methods` as one of the two thinnest sections because that benchmark carries most of its numbers
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:138`
- **The review says**: “movAPA builds the benchmark's reference sets and defines proximal and distal sites (SCS-331 note, L31 and L54 of bi2026benchmarking). Kind 1.”
- **Status**: SCS-331’s claim says the reference site sets were taken from outside resources and lifted to common assemblies; the tool’s role is note-only

#### 08-06 · OPEN · new · stands on note

- **Records**: SCS-001
- **Site**: `chapters/08-singlecell-spatial.qmd:52-58`, `sec-sc-structure`, the monocyte split
- **The record must state**: That Olivieri’s second individual is a blind test of the monocyte split.
- **Load-bearing**: high -- the close read says "Until it exists the chapter cannot say how many of its four positive cases repeat, in either direction", and calls `sec-sc-structure` the section the chapter itself calls load-bearing
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:153`
- **The review says**: “Olivieri's second individual as a blind test of the monocyte split (SCS-001 note). Kind 1. Until it exists the chapter cannot say how many of its four positive cases repeat, in either direction.”
- **Status**: SCS-001’s claim states the split and nothing about the second individual

#### 08-12 · OPEN · new · stands on note

- **Records**: SCS-342
- **Site**: `chapters/08-singlecell-spatial.qmd:1079-1081`, "A developmental switch from apically localised to unlocalised transcripts of the same gene"
- **The record must state**: That the stardust probe anneals along every transcript of the gene but one exon, so the developmental switch is not isoform-resolved.
- **Load-bearing**: high -- the close read calls it "Protective: without it a reader may take the switch as an isoform measurement", which in a book about isoforms is the reading that matters
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:173`
- **The review says**: “The stardust probe anneals along every transcript of the gene but one exon, so the developmental switch is not isoform-resolved (SCS-342 note, methods L64). Kind 1. Protective: without it a reader may take the switch as an isoform measurement.”
- **Status**: verified at :1079-1081, where the switch is stated with no probe caveat; SCS-342’s claim describes the stages and the punctate accumulation only

#### 08-02 · OPEN · new · stands on note

- **Records**: SCS-354
- **Site**: `chapters/08-singlecell-spatial.qmd`, the glioma long-read cohort counts; the chapter does not carry 13 against 11
- **The record must state**: That 13 glioma samples were obtained and 11 analysed.
- **Load-bearing**: medium -- kind 1, a missing denominator
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:142`
- **The review says**: “Glioma long-read cohort: 13 samples obtained, 11 analysed (SCS-354 note). Kind 1.”
- **Status**: 08-singlecell-spatial.yml written 19:01, the close read 22:12; SCS-354’s claim states only that neither cohort was produced by the analysing group

#### 08-03 · OPEN · new · stands on note

- **Records**: SCS-354
- **Site**: `chapters/08-singlecell-spatial.qmd`, the glioma cohort provenance sentences
- **The record must state**: That neither glioma cohort’s byline overlaps the analysing paper’s (its references 59 and 60).
- **Load-bearing**: medium -- a byline relation behind a citation, which the project requires a claim for
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:144`
- **The review says**: “Neither glioma cohort's byline overlaps the analysing paper's (SCS-354 note, references 59 and 60). Kind 1.”
- **Status**: SCS-354’s claim says the data were obtained from elsewhere and does not compare bylines

#### 08-04 · OPEN · ambiguous · stands on note · **ambiguous**

- **Records**: SCS-358
- **Site**: `chapters/08-singlecell-spatial.qmd`, the deconvolution benchmark sentence, now written as the book’s own statement
- **The record must state**: That the deconvolution benchmark predicts cell-type proportions throughout and evaluates nothing on transcript-level input.
- **Load-bearing**: medium -- the close read says it is kind 1 only "if a line states the predicted quantity; otherwise it stays the book’s own statement, as now written"
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:146`
- **The review says**: “The deconvolution benchmark predicts cell-type proportions throughout and evaluates nothing on transcript-level input (SCS-358 note). Kind 1 if a line states the predicted quantity; otherwise it stays the book's own statement, as now written.”
- **Status**: SCS-358’s claim gives the benchmark’s scope and method count; whether the absence can be anchored is unsettled by the close read itself

#### 08-05 · OPEN · new · stands on note

- **Records**: SCS-018, SCS-311
- **Site**: `chapters/08-singlecell-spatial.qmd`, the two mouse brain atlases
- **The record must state**: That the 2024 mouse brain atlas shares Joglekar and Tilgner with the 2021 one.
- **Load-bearing**: medium -- the close read says SCS-311 has the 2021 byline and the 2024 byline is unrecorded
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:150`
- **The review says**: “The 2024 mouse brain atlas shares Joglekar and Tilgner with the 2021 one (SCS-018 note). Kind 1; SCS-311 has the 2021 byline, the 2024 byline is unrecorded.”
- **Status**: SCS-311 states the 2021 byline; no claim states the 2024 byline or the overlap

#### 08-07 · OPEN · new · stands on note

- **Records**: SCS-345, SCS-226
- **Site**: `chapters/08-singlecell-spatial.qmd`, `sec-spatial`, the attribution sentences
- **The record must state**: That the reference used for robust cell type decomposition in `michielsen2026spatial` is gene-level.
- **Load-bearing**: medium -- the close read says it "would restore the sentence that every attribution in the section passes through a per-gene model"
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:156`
- **The review says**: “The reference used for robust cell type decomposition in michielsen2026spatial is gene-level (SCS-345 note names SCS-226). Kind 1.”
- **Status**: SCS-226’s claim names the method and the singlet filter and does not say the reference is gene-level

#### 08-08 · OPEN · new · stands on nothing

- **Records**: SCS-360
- **Site**: `chapters/08-singlecell-spatial.qmd:963`, "whose spots were deconvoluted with a reference-based tool"
- **The record must state**: That the deconvolution tool on the olfactory bulb slice is SPOTlight.
- **Load-bearing**: medium -- the claim says only "a reference-based gene-level tool", so the chapter cannot name it
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:160`
- **The review says**: “The deconvolution tool on the olfactory bulb slice is SPOTlight (SCS-360 claim says only "a reference-based gene-level tool"). Kind 1.”
- **Status**: verified at :963, where the chapter says "a reference-based tool" and names nothing

#### 08-09 · OPEN · ambiguous · stands on note · **ambiguous**

- **Records**: SCS-210
- **Site**: `chapters/08-singlecell-spatial.qmd`, the human CD4 T cell time course, described as "bulk"
- **The record must state**: That the libraries are RNA-seq of sorted populations rather than of single cells, which the note says the lines support.
- **Load-bearing**: medium -- the close read says the word "bulk" is absent from the document and the claim would have to be worded differently
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:162`
- **The review says**: “"Bulk" for the human CD4 T cell time course (SCS-210 note says the word is absent from the document). Probably unpromotable as stated; the claim would have to say "RNA-seq of sorted populations rather than of single cells"”
- **Status**: SCS-210’s claim says "RNA-seq of naive primary human CD4 T cells from three donors"; the close read itself calls it "probably unpromotable as stated"

#### 08-10 · OPEN · ambiguous · stands on note · **ambiguous**

- **Records**: SCS-216
- **Site**: `chapters/08-singlecell-spatial.qmd`, the per-cluster polyadenylation figures
- **The record must state**: Which measurement SCS-216’s per-cluster figures come from, Visium spots or the single-cell atlas.
- **Load-bearing**: medium -- the close read says SCS-216’s note flags it unresolved, so the chapter cannot say what was measured
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:166`
- **The review says**: “Which measurement SCS-216's per-cluster figures come from, Visium spots or the single-cell atlas (SCS-216 note flags it unresolved). Kind 1 if the paper settles it anywhere.”
- **Status**: SCS-216’s claim gives 657 significant events without saying which measurement they are from

#### 08-11 · OPEN · conditional · stands on lead

- **Records**: none
- **Site**: `chapters/08-singlecell-spatial.qmd`, the deleted sentence about a flat gene total beside a named switch
- **The record must state**: A flat-gene-total control beside a named switch, in bulk; if a record exists in another chapter’s file the sentence can return with a cross-reference.
- **Load-bearing**: medium -- the close read says the sentence was deleted and rests on a lead
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:169`
- **The review says**: “A flat-gene-total control beside a named switch, in bulk (the lead behind the deleted sentence). If a record exists in another chapter's file the sentence can return with a citation or a cross-reference.”
- **Status**: the sentence is deleted, so nothing in the chapter is unsupported today; the record is what would let it return

#### 08-13 · OPEN · ambiguous · stands on note · **ambiguous**

- **Records**: SCS-117, SCS-351
- **Site**: `chapters/08-singlecell-spatial.qmd`, the Longcell paragraph, which stays the book’s own statement
- **The record must state**: That nothing in the Longcell paper separates the reassignment’s contribution from the collapse’s.
- **Load-bearing**: medium -- the close read says it is "An absence in lines read; stays the book’s own statement unless a line says it"
- **Raised in**: `research/reviews/ch08/fable-read-2026-12-12.md:177`
- **The review says**: “Nothing in the Longcell paper separates the reassignment's contribution from the collapse's (SCS-117 and SCS-351 notes). An absence in lines read; stays the book's own statement unless a line says it.”
- **Status**: SCS-351’s claim says the consensus is not by itself what lifts the values; neither claim states the non-separation


---

## Chapter 09 -- annotations and catalogues

7 owed (7 open, 0 closed), 1 requested, 0 not a record.

### Owed, open first, then by how load-bearing the unsupported sentence is

#### 09-01 · OPEN · amend · stands on nothing

- **Records**: CAT-363, CAT-112
- **Site**: `chapters/09-catalogs.qmd:517`, "annotator used 115,901 of the one and 41,501 of the other"
- **The record must state**: CAT-363’s claim must be reconciled with CAT-112: one gives 115,091 Ensembl transcripts used and the other 115,901, and the chapter prints 115,901.
- **Load-bearing**: high -- a wrong digit in the book: the close read notes Review B reported this on 2026-12-05 and CAT-363 still carries the other figure
- **Raised in**: `research/reviews/ch09/fable-read-2026-12-12.md:114`
- **The review says**: “CAT-363 against CAT-112. CAT-363's claim gives 115,091 Ensembl transcripts used; CAT-112's claim and its stored quote give 115,901. The chapter uses 115,901. Review B reported this on 2026-12-05 and CAT-363 still carries the other figure.”
- **Status**: 09-catalogs.yml was last written 2026-12-05 and CAT-363’s claim still reads 115,091; verified against the chapter at :517
- **Note**: raised twice: by review B on 2026-12-05 and again by this close read

#### 09-04 · OPEN · new · stands on nothing

- **Records**: CAT-423
- **Site**: `chapters/09-catalogs.qmd`, the four APPRIS rates
- **The record must state**: The gene subsets behind the longest-isoform and most-expressed rates.
- **Load-bearing**: high -- the close read says "Until one does, the chapter cannot say the four rates have four denominators"
- **Raised in**: `research/reviews/ch09/fable-read-2026-12-12.md:121`
- **The review says**: “CAT-423. No claim carries the gene subsets behind the longest-isoform and most-expressed rates. Until one does, the chapter cannot say the four rates have four denominators.”
- **Status**: CAT-423’s claim describes the excluded P:3 tier and carries no subsets

#### 09-02 · OPEN · amend · stands on note

- **Records**: CAT-181
- **Site**: `chapters/09-catalogs.qmd:171`, "33,750 GENCODE transcripts tagged retained intron and 20,933 tagged nonsense"
- **The record must state**: Whether the 33,750 and 20,933 are counts in GENCODE release 41.
- **Load-bearing**: medium -- the close read says "The link is tighter in the note than in the claim"
- **Raised in**: `research/reviews/ch09/fable-read-2026-12-12.md:118`
- **The review says**: “CAT-181. The claim should say whether the 33,750 and 20,933 are counts in GENCODE release 41. The link is tighter in the note than in the claim.”
- **Status**: CAT-181’s claim prints both counts with no release named; verified against the chapter at :171

#### 09-03 · OPEN · amend · stands on nothing

- **Records**: CAT-165
- **Site**: `chapters/09-catalogs.qmd`, the RefSeq readthrough rule sentence
- **The record must state**: Which release "that release" is.
- **Load-bearing**: medium -- an unnamed release inside a rule the chapter states
- **Raised in**: `research/reviews/ch09/fable-read-2026-12-12.md:120`
- **The review says**: “CAT-165. The claim says "that release" without naming one.”
- **Status**: CAT-165’s claim states the readthrough rule and its recurrence threshold without naming a release

#### 09-05 · OPEN · new · stands on nothing

- **Records**: CAT-049
- **Site**: `chapters/09-catalogs.qmd:1303`, "run across 32 bovine tissues returned 31,824 loci and 99,044 transcript"
- **The record must state**: The read depth of the bovine run.
- **Load-bearing**: medium -- the close read says that without it "the chapter cannot contrast depth across the non-human catalogues"
- **Raised in**: `research/reviews/ch09/fable-read-2026-12-12.md:124`
- **The review says**: “CAT-049. No record gives the read depth of the bovine run, so the chapter cannot contrast depth across the non-human catalogues.”
- **Status**: CAT-049’s claim gives the loci and isoform counts with no depth; verified against the chapter at :1303

#### 09-06 · OPEN · new · stands on nothing

- **Records**: none (CAT-507 and CAT-420 are the model)
- **Site**: `chapters/09-catalogs.qmd`, the closing argument that no body arbitrates
- **The record must state**: An address block for the Chisanga 2022 annotation comparison, of the kind CAT-507 and CAT-420 already are.
- **Load-bearing**: medium -- the close read says the closing argument "would be stronger if the chapter could say which comparisons stand outside both projects"
- **Raised in**: `research/reviews/ch09/fable-read-2026-12-12.md:126`
- **The review says**: “Address blocks for two other annotation comparisons (Chisanga 2022, Alamancos 2015; Zhao 2015 has CAT-507). The closing argument that no body arbitrates would be stronger if the chapter could say which comparisons stand outside both projects.”
- **Status**: CAT-507 covers Zhao 2015 and CAT-420 McCarthy 2014; no CAT claim covers Chisanga 2022
- **Note**: one of two comparisons bundled into item 6; expanded per the register’s counting unit

#### 09-07 · OPEN · new · stands on nothing

- **Records**: none (CAT-507 and CAT-420 are the model)
- **Site**: `chapters/09-catalogs.qmd`, the closing argument that no body arbitrates
- **The record must state**: An address block for the Alamancos 2015 annotation comparison, of the kind CAT-507 and CAT-420 already are.
- **Load-bearing**: medium -- same finding, second comparison
- **Raised in**: `research/reviews/ch09/fable-read-2026-12-12.md:126`
- **The review says**: “Address blocks for two other annotation comparisons (Chisanga 2022, Alamancos 2015; Zhao 2015 has CAT-507).”
- **Status**: no CAT claim covers Alamancos 2015
- **Note**: one of two comparisons bundled into item 6


### Requested, with no sentence in the book depending on it

Promotable facts a review identified where no prose site was named. Listed so they are not lost; not counted among the owed records.

| id | records | what the record would state | type | status | raised in |
|---|---|---|---|---|---|
| 09-08 | CAT-270 | A ruling on whether the outcome of the three robustness checks may be stated, attributed to the authors. | `ambiguous` | OPEN | `research/reviews/ch09/fable-read-2026-12-12.md:130` |

---

## Review files read

Every file counted in the header.

| file | lines | rows |
|---|---:|---|
| `research/reviews/BOUNDARY-ch02-ch03.md` | 136 | - |
| `research/reviews/LEDGER.md` | 103 | - |
| `research/reviews/PICKUP.md` | 122 | - |
| `research/reviews/bylines/PASS-04-2026-12-12.md` | 301 | - |
| `research/reviews/bylines/PASS-2026-12-12.md` | 143 | - |
| `research/reviews/ch01/disclosures-audit-2026-12-12.md` | 556 | 1 |
| `research/reviews/ch01/fable-read-2026-12-12.md` | 228 | 10 |
| `research/reviews/ch01/prose/HANDBACK.md` | 436 | - |
| `research/reviews/ch02/bylines/PASS-2026-12-12.md` | 458 | - |
| `research/reviews/ch02/cases/CASES-REPORT.md` | 274 | - |
| `research/reviews/ch02/coverage/OUTLINE.md` | 434 | - |
| `research/reviews/ch02/coverage/REPORT.md` | 259 | - |
| `research/reviews/ch02/drafts-corrected-2026-12-12.md` | 533 | - |
| `research/reviews/ch02/drafts-recheck-2026-12-12.md` | 1232 | - |
| `research/reviews/ch02/fable-read-2026-12-18.md` | 456 | - |
| `research/reviews/ch02/gaps/TREE-REPORT.md` | 424 | - |
| `research/reviews/ch02/prose/HANDBACK.md` | 904 | - |
| `research/reviews/ch02/records/CORRECTIONS-2026-12-12.md` | 739 | - |
| `research/reviews/ch02/records/LEFTOVERS-2026-12-12.md` | 1065 | - |
| `research/reviews/ch02/records/REVIEW-2026-12-12.md` | 1470 | - |
| `research/reviews/ch03/coverage/OUTLINE.md` | 966 | - |
| `research/reviews/ch03/coverage/REPORT.md` | 335 | - |
| `research/reviews/ch03/fable-read-2026-12-12.md` | 234 | 16 |
| `research/reviews/ch03/gaps/TREE-REPORT.md` | 335 | - |
| `research/reviews/ch03/prose/REPORT.md` | 848 | - |
| `research/reviews/ch03/traps/REPORT.md` | 118 | - |
| `research/reviews/ch03/uncited-triage-2026-12-18.md` | 814 | - |
| `research/reviews/ch04/fable-read-2026-12-12.md` | 259 | 10 |
| `research/reviews/ch04/prose/HANDBACK.md` | 414 | - |
| `research/reviews/ch05/fable-read-2026-12-12.md` | 236 | 19 |
| `research/reviews/ch05/promotions/PASS-2026-12-12.md` | 545 | - |
| `research/reviews/ch05/prose/HANDBACK.md` | 595 | - |
| `research/reviews/ch05/sections-2-and-4-2026-12-18.md` | 220 | - |
| `research/reviews/ch06/APPLIED-2026-12-12.md` | 278 | 1 |
| `research/reviews/ch06/fable-read-2026-12-12.md` | 285 | 16 |
| `research/reviews/ch06/prose-HANDBACK.md` | 471 | - |
| `research/reviews/ch06/records/PASS-2026-12-12.md` | 533 | - |
| `research/reviews/ch07/A.md` | 187 | - |
| `research/reviews/ch07/B.md` | 396 | - |
| `research/reviews/ch07/C-full.md` | 258 | - |
| `research/reviews/ch07/C.md` | 67 | - |
| `research/reviews/ch07/D.md` | 493 | - |
| `research/reviews/ch07/E.md` | 565 | - |
| `research/reviews/ch07/F.md` | 477 | - |
| `research/reviews/ch07/G.md` | 476 | - |
| `research/reviews/ch07/H.md` | 550 | - |
| `research/reviews/ch07/NOTE-DEFECTS.md` | 223 | - |
| `research/reviews/ch07/NOTES.md` | 461 | - |
| `research/reviews/ch07/PROMOTIONS.md` | 343 | - |
| `research/reviews/ch07/blocks-101-259.md` | 386 | - |
| `research/reviews/ch07/fable-read-2026-12-12.md` | 368 | 6 |
| `research/reviews/ch07/prose/R1.md` | 515 | - |
| `research/reviews/ch07/prose/R2.md` | 515 | - |
| `research/reviews/ch07/prose/R3.md` | 656 | - |
| `research/reviews/ch07/prose/R4.md` | 893 | - |
| `research/reviews/ch07/uncited-triage-2026-12-18.md` | 720 | - |
| `research/reviews/ch08/A.md` | 552 | - |
| `research/reviews/ch08/B.md` | 523 | - |
| `research/reviews/ch08/C.md` | 818 | - |
| `research/reviews/ch08/PROMOTIONS.md` | 423 | - |
| `research/reviews/ch08/fable-read-2026-12-12.md` | 203 | 13 |
| `research/reviews/ch08/prose/CUTS.md` | 801 | - |
| `research/reviews/ch08/prose/R1.md` | 602 | - |
| `research/reviews/ch08/prose/R2.md` | 191 | - |
| `research/reviews/ch08/prose/R3.md` | 198 | - |
| `research/reviews/ch08/prose/R4.md` | 412 | - |
| `research/reviews/ch08/prose/R5.md` | 311 | - |
| `research/reviews/ch09/A.md` | 619 | - |
| `research/reviews/ch09/B.md` | 515 | - |
| `research/reviews/ch09/C.md` | 554 | - |
| `research/reviews/ch09/D.md` | 450 | - |
| `research/reviews/ch09/E.md` | 609 | - |
| `research/reviews/ch09/F.md` | 587 | - |
| `research/reviews/ch09/NOTE-AUDIT-AB.md` | 850 | - |
| `research/reviews/ch09/NOTE-AUDIT-CD.md` | 1126 | - |
| `research/reviews/ch09/NOTE-AUDIT-EF.md` | 1383 | - |
| `research/reviews/ch09/NOTE-AUDIT-SUMMARY.md` | 133 | - |
| `research/reviews/ch09/contradictions/REPORT.md` | 205 | - |
| `research/reviews/ch09/corrections/RULINGS-OUTSTANDING.md` | 212 | - |
| `research/reviews/ch09/corrections/STALE-NOTES.md` | 42 | - |
| `research/reviews/ch09/coverage/R1-OUTLINE.md` | 376 | - |
| `research/reviews/ch09/coverage/R1.md` | 682 | - |
| `research/reviews/ch09/coverage/R2-OUTLINE.md` | 546 | - |
| `research/reviews/ch09/coverage/R2.md` | 663 | - |
| `research/reviews/ch09/coverage/SYNTHESIS.md` | 298 | - |
| `research/reviews/ch09/fable-read-2026-12-12.md` | 131 | 8 |
| `research/reviews/ch09/final/REPORT.md` | 356 | - |
| `research/reviews/ch09/final2/REPORT.md` | 506 | - |
| `research/reviews/ch09/final3/REPORT.md` | 150 | - |
| `research/reviews/ch09/gaps/BUILD-REPORT.md` | 268 | - |
| `research/reviews/ch09/gaps/TREE-REPORT.md` | 385 | - |
| `research/reviews/ch09/promotions2/P1-REPORT.md` | 481 | - |
| `research/reviews/ch09/promotions2/REQUESTS.md` | 336 | - |
| `research/reviews/ch09/promotions3/P1-REPORT.md` | 343 | - |
| `research/reviews/ch09/prose/A.md` | 937 | - |
| `research/reviews/ch09/prose/B.md` | 289 | - |
| `research/reviews/ch09/records/ARITHMETIC-2026-12-18.md` | 381 | - |
| `research/reviews/ch09/rulings/REPORT.md` | 401 | - |
| `research/reviews/ch09/rulings2/OUTSTANDING.md` | 70 | - |
| `research/reviews/ch09/rulings2/REPORT.md` | 464 | - |
| `research/reviews/ch10/A.md` | 834 | - |
| `research/reviews/ch10/B.md` | 982 | - |
| `research/reviews/ch10/C.md` | 780 | - |
| `research/reviews/ch10/D.md` | 557 | - |
| `research/reviews/ch10/DISPATCH-NOTE.md` | 40 | - |
| `research/reviews/ch10/E.md` | 649 | - |
| `research/reviews/ch10/F.md` | 719 | - |
| `research/reviews/ch10/G.md` | 712 | - |
| `research/reviews/ch10/SUMMARY.md` | 102 | - |
| `research/reviews/ch10/corrections/A-REPORT.md` | 497 | - |
| `research/reviews/ch10/corrections/B-REPORT.md` | 221 | - |
| `research/reviews/ch10/corrections/CD-REPORT.md` | 465 | - |
| `research/reviews/ch10/corrections/EF-REPORT.md` | 416 | - |
| `research/reviews/ch10/corrections/G-REPORT.md` | 359 | - |
| `research/reviews/ch10/corrections/RULING-gtex-doi.md` | 59 | - |
| `research/reviews/ch10/fable-read-2026-12-12.md` | 230 | - |
| `research/reviews/ch10/final/DIGITS-REPORT.md` | 422 | - |
| `research/reviews/ch10/prose/HANDBACK.md` | 493 | - |
| `research/reviews/ch10/records/ARITHMETIC-2026-12-18.md` | 599 | - |
| `research/reviews/ch11/A.md` | 676 | - |
| `research/reviews/ch11/B.md` | 905 | - |
| `research/reviews/ch11/C.md` | 672 | - |
| `research/reviews/ch11/CROSS-BLOCK.md` | 220 | - |
| `research/reviews/ch11/D.md` | 634 | - |
| `research/reviews/ch11/DISPATCH-NOTE.md` | 69 | - |
| `research/reviews/ch11/E.md` | 448 | - |
| `research/reviews/ch11/F.md` | 805 | - |
| `research/reviews/ch11/G.md` | 869 | - |
| `research/reviews/ch11/MATRIX.md` | 882 | - |
| `research/reviews/ch11/SUMMARY.md` | 107 | - |
| `research/reviews/ch11/corrections/A-REPORT.md` | 338 | - |
| `research/reviews/ch11/corrections/B-REPORT.md` | 437 | - |
| `research/reviews/ch11/corrections/C-REPORT.md` | 511 | - |
| `research/reviews/ch11/corrections/DE-REPORT.md` | 556 | - |
| `research/reviews/ch11/corrections/FG-REPORT.md` | 605 | - |
| `research/reviews/ch11/corrections/MATRIX-REPORT.md` | 393 | - |
| `research/reviews/ch11/fable-read-2026-12-12.md` | 425 | - |
| `research/reviews/ch11/promotions/P1-REPORT.md` | 576 | - |
| `research/reviews/ch11/prose/HANDBACK.md` | 336 | - |
| `research/reviews/ch11/prose/REPORT.md` | 83 | - |
| `research/reviews/ch11/secondread/PRO-387-404.md` | 145 | - |
| `research/reviews/ch11/secondread/PRO-405-417.md` | 203 | - |
| `research/reviews/ch12/BRAF-A.md` | 392 | - |
| `research/reviews/ch12/BRAF-B.md` | 520 | - |
| `research/reviews/ch12/fable-read-2026-12-12.md` | 362 | - |
| `research/reviews/ch12/prose/HANDBACK.md` | 797 | - |
| `research/reviews/ch12/records/PASS-2026-12-12.md` | 431 | - |
| `research/reviews/ch13/fable-read-2026-12-12.md` | 312 | - |
| `research/reviews/ch13/prose/HANDBACK.md` | 845 | - |
| `research/reviews/merge-blocks-fixes-2026-12-18.md` | 271 | - |
| `research/reviews/notes-ch09.md` | 590 | - |
| `research/reviews/notes-ch10.md` | 531 | - |
| `research/reviews/notes-ch11.md` | 307 | - |
| `research/reviews/prose-audit-2026-12-12-evening.md` | 1184 | - |
| `research/reviews/prose-audit-2026-12-12-late.md` | 1482 | - |

155 files.
