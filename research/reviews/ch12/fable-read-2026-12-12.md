# Chapter 12 close read — hand-back, 2026-12-12

Target: `chapters/12-proteoforms-drugs.qmd`, 6,888 words and 360 sentences at the
start of this pass, 7,090 words and 368 sentences at the end, mean sentence
length 18.5 to 18.6. Nothing else was touched. Nothing was staged or committed.

Read end to end against `research/12-proteoforms-drugs.yml` (146 records,
DRG-001 to DRG-158, dumped as id + claim + note + bibkey + year + `text_access`
+ lines + confidence) and its 48 leads, plus `research/SCHEMA.md`,
`CONTRIBUTING.md`, `research/reviews/ch12/prose/HANDBACK.md` and
`research/reviews/ch12/records/PASS-2026-12-12.md`. Both reviews were treated as
model output and every finding was re-derived from the records. Two of the prose
review's own prescriptions had been carried out in a way the records do not
license, and those are changes 4 and 13 below.

All seven CI checks pass on the finished file: `check_overlap`,
`check_claim_echo`, `check_citations`, `check_figures`, `check_style`,
`check_accounting`, `check_xrefs`. `build_bib.py --check` reports
`references.bib` up to date. They also all passed before the pass began, so no
gate found any of what follows.

---

## Changes made — 26 changes

Numbered 1 to 26 below. Several landed in one edit: changes 1, 2 and 3 are the
single rewrite of the byline paragraph, and 14 is one edit carrying two repairs.

Grouped by the kind of defect. Record id for every factual change.

### A. Said more than the record (priority 1)

**1. The byline paragraph in `#sec-measuring` asserted a laboratory identity
both its records refuse.** [DRG-150, DRG-151]
The chapter read "Both results point the same way, and one document establishes
that they are one laboratory's." DRG-150's note says in terms: "It does not
license calling the three one laboratory on the strength of names alone." DRG-151's
note: "It does NOT license calling all four of the chapter's measurement sources
one laboratory: nothing read says that, and the step from a repeated name to a
shared laboratory stays this project's reading." This is the repair for
severity 1-1 overshooting: the records pass delivered exactly the right records
and the prose then took them one step past their licence.
Now: "one document shows how much their author lists share", the byline facts as
DRG-150 states them, the Sheynkman-laboratory tool statement as DRG-151 states
it, and then, in the book's own voice and uncited, "Reading three author lists
that overlap this way as one programme's work is this book's own inference and no
paper's statement."

**2. Same paragraph: the grant clause was dropped.** [DRG-151]
"records the study's grant as held by the same person" silently identified
G.M.S., which is what DRG-151's claim says, with the name all three bylines end
on, which is what DRG-150 says. That identification is a step neither record
takes, it added nothing the tool statement does not already carry, and writing
it out as initials would have put a six-word sentence past `check_style`. Cut.

**3. The two long-read papers are now named by what the chapter used them for.**
[DRG-150]
"the complete author lists of both long-read papers, sixteen names and ten"
became "the complete author lists of the two long-read papers used here, sixteen
names for the search-database result and ten for the per-gene shortfall", which
is DRG-150's own labelling. A reader meeting the 57 per cent and the 1 per cent
120 lines earlier could not otherwise tell that the disclosure covered them.

**4. "What each record states is how assignment was done" leaked the review's
vocabulary into the prose.** [DRG-065, DRG-066]
The severity 2-7 repair was written as a sentence about this book's records,
which a reader of the book cannot parse. Now: "Each paper states how its
assignments were made, and neither states that nothing outside its list was
there to be found." Same scope, no internal machinery.

**5. The closing section still carried one unscoped count of how much evidence
exists.** [DRG-074, and the lead on the CD19 denominator]
Severity 2-7 was fixed in the body ("the deeply sequenced series read for this
book") and not in the closing, which still read "the dominant mechanism in the
one deeply sequenced series". "The one" is a census of the literature that no
record supports, and the leads say the denominator is unavailable. Now scoped to
"the deeply sequenced series read for this book", matching the body.

**6. An evidence-strength verdict was lifted out of a note, in the note's own
internal words.** [DRG-115 note]
"in CD20, where the record set's cleanest experiment sits" echoed DRG-115's note
("the single most useful result in the record set") and used "record set" in
front of a reader. Now "which supplies the cleanest experiment of the three",
which is the book's own comparison of three experiments it has just described,
and the section heading already says it. The following sentence went from "No
record here grades its own evidence" to "No study read here grades the strength
of its own evidence".

**7. A review's framing was attributed a wording it does not use.** [DRG-002]
The chapter said protein forms are "a therapeutic target and not only a
measurement problem, which is that argument's own wording for what the placement
buys." DRG-002's stored audit quote is "They are the crucial link between
genotype and phenotype", so that wording is the record's, not the paper's.
Calling it the argument's own wording attributes the book's restatement to the
source. The clause is cut; the sentence now states DRG-002 and cites it.

**8. A hedge in the claim was dropped in the prose.** [DRG-044]
DRG-044: a proteoform-blind drug "may work against some of that gene's protein
forms and not others, resulting in adverse effects or a failure to achieve the
expected outcome." The chapter split that into two sentences and the second lost
the modal: "The result is adverse effects, or a failure to achieve what was
expected." Now "The consequence can be adverse effects, or...".

**9. A hedge's scope word, still missing after the first repair.** [DRG-098]
"rather than from a prospective comparison" → "rather than from a prospective
comparison of cutoffs". Severity 3 item, unrepaired.

**10. An ordinal the record deliberately refuses.** [DRG-158]
The chapter called PD-L1v178 "A third truncated form of the gene". DRG-158's
note: "The lead calls v178 'a third variant'; L50 says five splicing variants
were identified, so this record says one of the truncated forms and gives no
ordinal." Now "Another truncated form".

**11. A limitation strengthened past its record.** [DRG-071]
"Four patients support no inference of any kind" where DRG-071 says "Four
patients support no statistical inference". The chapter was more conservative
than its record, which is still a claim about the evidence that no record makes.
Now "Four patients are too few to support any statistical inference", which also
clears the seven-word floor. The same sentence regained DRG-071's middle term,
"detectable in the non-responder", which the chapter had dropped.

**12. An inference sat behind a citation that does not carry it.** [DRG-157]
"No limit of detection for that peptide appears anywhere in the main text held
here, so nothing separates a genuine absence from an assay floor
[@mageean2015rasisoform]" put the book's reading inside the cited sentence. Now
the absence is stated and cited as DRG-157 states it, including "and no other
sensitivity figure", and the inference stands as its own uncited sentence:
"Nothing in it therefore separates a genuine absence from an assay floor."

### B. Simply wrong (priority 3)

**13. A comparison the numbers contradict.** [DRG-045, DRG-049]
"Those two counts run in opposite directions on proteoforms and on proteins,
because the first went deep on two cell lines while the second went wide across
organs." The deep survey reports 23,622 proteoforms and 2,332 proteins; the
five-organ survey reports 11,466 and 740. Both figures are higher in the first,
so the counts run the same way, not opposite ways. Neither review caught this.
Now: "The deeper survey reports more on both counts, which is what two cell
lines read deeply buy over five organs read broadly."

**14. A wrong referent on the CD20 transcript levels.** [DRG-114]
"Cells given V1 or V2 had no detectable CD20, while carrying raised levels of
their own transcript" reads as though only the V1 and V2 cells carried raised
transcript. DRG-114: "all three carried elevated levels of their own transcript."
Now "although all three lines carried raised levels of their own transcript",
and the dropped detection method is back: "no CD20 detectable by flow cytometry".

**15. "The control for that experiment was not inert either."** [DRG-154]
"either" has no prior negative to attach to. Cut, and the sentence re-wrapped
where the first repair had left a break mid-clause.

**16. A dropped denominator word.** [DRG-098] "at least 75 per cent of its
cells" → "of the tumour cells in it". The record's threshold is in tumour cells.

**17. A dropped tumour type.** [DRG-031] "Lines made resistant to the antibody"
→ "Breast cancer lines made resistant", which is DRG-031's own wording.

**18. Corpus-scope phrasing made consistent with the rest of the book.**
"not resolved by anything in this corpus" and "The review is in this corpus"
became "this book's corpus", which is the form eight other chapters use.

### C. Readability (priority 2)

**19. A topic sentence that contradicted its own paragraph.**
"A named drug target shows how complete that failure can be" opened the Ras
paragraph, which then reports that the authors' stated reason for the
non-detection is transcript-level rather than an assay limit [DRG-157]. The
paragraph no longer illustrates a complete measurement failure. Now "A named
drug target shows how little a missing signal settles."

**20. The nanobody paragraph offered two antibodies as its own precedent.**
[DRG-040, DRG-041, DRG-021, chapter 11 `@sec-rps24-consequence`]
"RPS24 showed in @sec-rps24-consequence that reagents of this selectivity can be
made for a difference of three residues, and zolbetuximab shows the same" sat
inside the single-domain-antibody paragraph, so "reagents of this selectivity"
read as nanobodies, which neither reagent is. The sentence is now its own
paragraph, placed after the circularity so it reads as the counterweight to it,
and names the modality the sources name: "Antibodies that discriminate between a
gene's protein forms already exist, which is what stops that circle being a dead
end." The cross-reference carries the claim: chapter 11 says antibodies were
raised against the three RPS24 ends, and DRG-021 calls zolbetuximab a monoclonal
antibody.

**21. Three paragraphs re-wrapped** where earlier repairs had left 85-to-104
character lines and a clause break in the middle of a sentence. No wording
changed by the re-wrap; two blank-line and duplicate-line artifacts it created
were caught and repaired before the final gate run, and the finished diff shows
only intended changes.

### D. Material the records held and the chapter did not use

Added because each closes an asymmetry in how the chapter treats the standing of
its own evidence, which is the axis the prose review judged weakest.

**22. The third BRAF frequency, and the authorship overlap behind the three.**
[DRG-138, DRG-148]
The chapter gave two counts and told the reader the second shares no author with
the first, which invites the reading that these are two independent measurements
of one quantity. DRG-148 exists precisely because an earlier writing pass
"dropped the whole frequency range rather than state it wrongly", and its note
says what it licenses: "that the published counts range from thirteen per cent
upward across series that share authors". Added, in words not digits: "A third
series put the frequency lower, at six of forty-eight progressing tumours with
matched pre-treatment RNA, and it shares eight authors with the first report. The
three published counts are therefore not three independent cohorts." DRG-139's
prohibition ("DO NOT WRITE 'ABOUT THIRTY PER CENT'") and DRG-141's (never set
0.4 per cent of all melanomas beside a progressing-tumour frequency) are both
still obeyed. A side effect: `shi2014acquiredresistance` was the chapter's one
uncited bibkey, so the first-draft callout's "Four of the BRAF sources reached
this book as PDFs" is now true of the chapter as well as the file, which
resolves the uncertainty the prose review flagged on that sentence.

**23. The claudin-18 cutoff spread.** [DRG-025]
The chapter stated the equivalent for FGFR2b ("How common the isoform is depends
on who measured it") and never for claudin-18, although DRG-025 holds it and a
lead holds the regulator's own version of it. Added, with the source marked as a
review, which also answers one instance of severity 2-1: "How many patients
qualify therefore depends on which antibody and which cutoff a trial used, and a
review of this target calls those clinical cutoffs inconsistent between trials."

**24. The negative control for the soluble-decoy mechanism.** [DRG-158]
The chapter had the secretion and stability legs of the PD-L1v178 result and not
the resistance leg, which is the bound the paragraph claims to be drawing. Added:
"In mice the mouse equivalent of that form did not make tumours resistant to the
antibody, where the equivalent of one secreted form did." DRG-158's constraints
are kept: the mouse comparison is singular, the group sizes live in a figure
legend and are not stated, and no causal link is drawn from the lost
glycosylation sites.

**25. The framing review's byline relation.** [DRG-152]
Severity 1-1's remaining half. The review that opens and closes the chapter
carries the first and last author of the targeted peptide experiment, and the
chapter said so nowhere. Added to the existing abstract-only callout, with the
provenance DRG-152 insists on: "Its five-name author list begins and ends on the
two authors of the targeted peptide experiment of @sec-measuring, and that list
was read from this book's metadata and from three other papers' reference entries
rather than from a byline the corpus holds."

### E. Boundary with chapter 11

**26. The missing cross-reference of B-2.** The same study
(`miller2022longreadproteogenomics`) is read by chapter 11 as a near-null result
on new sequence and by chapter 12 as the protein-side payoff of long reads, with
no link in either direction. Added one sentence: "@sec-search-database takes up
the same study from the other side, on how much sequence the long reads added."
Deliberately neutral about chapter 11's verdict, so it cannot go stale if that
chapter's wording changes. **It does depend on `#sec-search-database` surviving
in `chapters/11-transcript-to-protein.qmd`**, which another agent is editing
right now; `check_xrefs.py` was clean when this pass finished, but whoever
merges should re-run it. The reciprocal pointer from chapter 11 is not mine to
add.

B-1 was already repaired before this pass: the closing now reads "In one
experiment in one human cell type, 106 genes, about one per cent of those with
any peptide evidence", which carries the scope chapter 11's rule demands. I
checked chapter 11's rule at `#sec-digest-reach` and did not change the chapter
12 sentence.

---

## Found and deliberately not changed

**The draft-status callout is stale.** It opens "not yet reviewed by a second
reader, except for the BRAF section". The chapter has now had a full prose
review, a records pass and this read. Draft status is not in this pass's remit
and belongs to whoever marks the chapter done, so it is reported rather than
edited.

**Severity 2-3 is unrepaired and needs a record, not prose.** "A candidate lesion
arrived four years later" still reads as outside progress on the 2011 proposal.
DRG-124's note has the fact ("Salton, Poulikakos and Misteli are authors of both,
so the mechanism was supplied by the same programme that proposed it") and a note
is not citable. No wording available to me removes the implication without
asserting the overlap, so the sentence stands. Owed below.

**DRG-119, the only patient-level test of the splicing lesion, is still unused.**
The chapter kills the substitution on three cell-line counts and never mentions
that an independent group found wild-type sequence at both positions in three
resistant patients, before treatment and at progression. The claim itself says
"An independent group", so it is citable. I left it out because the substitution
is already dead on three counts and nothing in the chapter depends on a fourth,
which is the test `CONTRIBUTING.md` sets for adding text. It is the strongest
remaining addition if a later pass wants one.

**The "neighbours arguing over shared samples" sentence rests on a lead.** "Several
re-sequence or re-analyse the same patients from the same centre" is a fact about
the papers, readable in them, and it is in a lead rather than a claim. The prose
review endorsed the sentence as "correct, and good", and cutting a true and
load-bearing caveat would make the chapter worse, so it stands. Owed below.

**Five review sources remain in the reporting voice.** Severity 2-1's
`vanfossen2025nanobodies` and `cui2026proteoformdegradation` paragraphs state a
review's general properties and a review's argument without marking either as a
review. `katoh2026cldn18` is now marked once (change 23). I did not mark the
other two: no claim on either source says "review", and calling a source a review
from its title and journal alone is a bibliographic judgement, not a licensed
edit. The chapter has in-chapter precedent for doing it (`xu2024topdown` at
`:36`), so an editor may reasonably decide the other way; the hedge repair at
change 8 is the part that was unambiguously owed.

**`@sec-cancer-therapeutics and @sec-sma cover examples of the second and
third.`** I did not re-verify inside chapters 6 and 7 which of
immunotherapy, oligonucleotides and small molecules each section actually covers.
`check_xrefs` proves the targets exist; it does not prove they carry this. The
prose review states it checked all eight outgoing references and found them
sound, and I did not re-derive that.

**`DRG-050`'s internal conflict is not disclosed.** The chapter uses the L12
figures for the matched-input comparison; the paper's own abstract gives
different figures for the 25-cell input, which a lead says a human should resolve.
Nothing in the chapter depends on the 25-cell input, so no sentence is wrong. Left
as is.

---

## Records owed

Each is a kind-1 note or lead fact (readable in the paper, so promotable under
`SCHEMA.md`), and each currently blocks a sentence the chapter either cannot say
or says without licence.

1. **`salton2015braf` against `poulikakos2011braf`** — the byline overlap in
   DRG-124's note. Severity 2-3. Without it the chapter cannot stop "A candidate
   lesion arrived four years later" reading as independent progress.
2. **`ajiro2015brafbranchpoints` materials provenance** — DRG-142's note: "These
   authors took the cells from the group that proposed the substitution, so the
   materials are shared and the analysis is not." The chapter presents the
   branch-point mapping as independent; the analysis is, the material is not.
3. **The CD19 cohort overlap** — the lead names an anchor
   (`chen2022cd19genomic`, PMC9808313 L27, re-sequencing six of the same
   samples). This is the only evidence behind the chapter's "same patients from
   the same centre" sentence, which is currently unlicensed.
4. **`kermani2026cd20nono` against `ang2023cd20utr`** — DRG-118's note says
   "Independent of the Ang laboratory (Mainz, not Philadelphia)". The chapter
   asserts preprint-versus-journal provenance in its place, which is not the fact
   that gives the contrast its force. Severity 3.
5. **The single-fibre result's gene-family caveat** — DRG-064's note: the
   proteoforms resolved above 200 kDa are products of different genes rather than
   splice isoforms of one gene, and they share over 80 per cent sequence homology
   (its own L29). The note says this "travels with any sentence that sets the two
   mass windows side by side", and the chapter sets them side by side. For a book
   about isoforms this is the caveat that decides what the 223 kDa result proves,
   and it has no claim.
6. **`rha2025fgfr2bprevalence` against `wainberg2024fight`** — already known to be
   owed (severity 2-2, job 5 of the records pass). Change 20 attributes the
   comparison to the prescreening report itself, which is as far as DRG-109 goes;
   the byline overlap is still unsayable.
7. **`dam2026cd19exon2` against `barnkob2022carisoform`** — already known to be
   owed. **On the count the records pass asked to have re-derived:** from the two
   `source.authors` fields in this file, `barnkob2022carisoform` is "Bogetofte
   Barnkob, M.; Vitting-Seerup, K.; Rønn Olsen, L." and `dam2026cd19exon2` carries
   "Vitting-Seerup, K.; Barnkob, M. B.; Olsen, L. R.". Exactly one name matches
   as a string, which is what the file's own lead counted. The other two match
   only if "Bogetofte Barnkob, M." is "Barnkob, M. B." and "Rønn Olsen, L." is
   "Olsen, L. R.", which is a permutation of surname and initials rather than a
   match. So the prose review's "all three" is probably right and is not
   established by these fields, and it still has to be read at the two bylines.
   Both estimates are from metadata; neither byline was opened by this pass.
8. **Severity 2-5's design description** remains in no record and the chapter no
   longer asserts it, so nothing is owed for the prose; a record comparing the two
   AR-V7 cohorts' designs would let the chapter say more than "nothing read for
   this book compares the two designs".
