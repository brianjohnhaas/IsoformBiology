# Chapter 11 records review — block F (PRO-278 to PRO-346, 46 records)

Reviewer: records against sources. Read-only; `research/11-transcript-to-protein.yml`
was not edited. Every cited line was dumped whole to
`.../scratchpad/blockF/lines/` with `paperclip cat --lines` and read from the dump;
no corpus read was piped through `head` or `cut`.

## First, the dispatch premise

The dispatch said no record in this file declares a `tier`. That is true only of a
top-level `tier:` key, which no record in the book uses. **45 of my 46 records carry
`tier: <description>` inside `note:`**; file-wide, 253 of 316 do. The only record in
this block with no tier string is **PRO-346**.

I checked this before writing anything, so **no existing tier was overwritten and no
record was edited.** I wrote one tier, for PRO-346, and it appears below as a
recommendation, not as a change to the file. The coordinator's mid-task correction
matches what I had already found.

Every record in this block has a `note:`, so the "39 records with no note" cohort is
not here.

## Verdict table

| id | verdict | flags |
|---|---|---|
| PRO-278 | ok | |
| PRO-279 | ok | |
| PRO-281 | ok | tier describes the reviewer's act |
| PRO-282 | ok | note stale, and its stated premise is now false |
| PRO-283 | ok | |
| PRO-284 | ok | legend is the subject of the claim, not its hidden source |
| PRO-285 | qualifier lost | note forbids a derivable statement |
| PRO-286 | ok | |
| PRO-287 | ok | |
| PRO-288 | ok | note fact from uncited L33 |
| PRO-289 | ok | |
| PRO-290 | qualifier lost | |
| PRO-291 | ok | note misnames the duplicate line; cross-block sharers undeclared |
| PRO-292 | ok | cross-block sharers undeclared |
| PRO-293 | ok | cross-block sharers undeclared |
| PRO-294 | ok | |
| PRO-295 | ok | |
| PRO-296 | ok | note stale (RESOLVE_FROM_DOI) |
| PRO-297 | ok | |
| PRO-298 | ok | |
| PRO-299 | ok | |
| PRO-300 | ok | |
| PRO-301 | ok | |
| PRO-302 | ok | note names the wrong third sharer of L37 |
| PRO-303 | ok | |
| PRO-304 | ok | note names the wrong third sharer; note's attribution of a citation is wrong |
| PRO-305 | scope too wide | note states the opposite of the truth about a shared line |
| PRO-306 | ok | tier describes the reviewer's act; note stale |
| PRO-307 | ok | **caption is the sole anchor** |
| PRO-308 | ok | note stale; one unsupported specificity |
| PRO-309 | ok | note states an assay the cited line does not |
| PRO-310 | tier wrong | |
| PRO-311 | ok | claim facts on uncited lines, one of them caption-only |
| PRO-312 | ok | |
| PRO-313 | ok | |
| PRO-314 | ok | **note attributes a cited study to the wrong group** |
| PRO-315 | qualifier lost | caption-sourced, and misread |
| PRO-316 | number wrong | |
| PRO-317 | ok | note facts from caption L30 |
| PRO-318 | qualifier lost | note's scoped negative is contradicted by P62847 L6 |
| PRO-341 | ok | shared anchor undeclared on this side |
| PRO-342 | ok | silent cell-line correction; figure from uncited line |
| PRO-343 | qualifier lost | |
| PRO-344 | ok | claim facts on uncited L7 and L97 |
| PRO-345 | ok | shared anchor undeclared on this side; cohort qualifier missing; tier/note incomplete |
| PRO-346 | ok | no tier; preprint/DOI divergence declared only by cross-reference |

**Counts: ok 38, qualifier lost 5, number wrong 1, scope too wide 1, tier wrong 1,
direction reversed 0, source metadata wrong 0, cannot check 0.**

The arithmetic held, as five chapters predicted. Every figure in the block sat on its
cited line with the right denominator, units, cohort and arm, with the single
exception of PRO-316, and that one is a complement the record computed rather than a
figure it misread. The defects are in the sentences about the evidence.

---

## Defects, in the order they would most change what the chapter says

### PRO-316  number wrong
```
claim says: "sixty-three were unchanged between normal and low oxygen, and this gene
             was singled out from the five that changed"
source says: the results text counts six events above the threshold, not five, and
             its own figure legend's categories do not sum to 68. L21: "Only 6/68
             ASEs displayed >=10% PSI difference between normoxia and hypoxia (dPSI),
             while the majority (40/68) of ASEs had 0% dPSI"; "Of the six ASEs that
             displayed a dPSI of >=10%, we chose to investigate five events ...
             eliminating RPLP0 due to low detection." The L22 legend: "Five ASEs
             (boxed) had a dPSI >= 10%. Nineteen ASEs had a dPSI < 10%, 40 had a dPSI
             = 0%, and the dPSI was unable to be calculated for three ASEs" -- which
             totals 67. The cited L37 gives "most (63/68) ... were conserved", a
             discussion figure the results text and the legend each contradict.
lines read: PMC7025504 L21, L22, L25, L37
```
Two separate problems. The "five that changed" is the number the authors chose to
*investigate*, not the number that changed; six exceeded the threshold. And
"unchanged" reads the threshold as a flag: only 40 of 68 had dPSI = 0, while 19 had a
dPSI below ten per cent and three could not be calculated. A chapter sentence built on
this record would state a clean 63/5 split that no single sentence of the paper
supports.

Also: the claim's scope "in one human cell line" is right (HEK293) but sits on L21,
which the record does not cite. The authors' fuller reason for choosing this gene is
on L25, which adds a second criterion the claim does not carry: "the ASE in RPS24 is
the only event that corresponds to the canonical, curated transcripts (NCBI RefSeq)
while also affecting the coding sequence."

### PRO-307  caption is the sole anchor, and the body says the same thing
```
claim says: "the short and the long variants were each amplified from polysome
             fractions, and cell lines each expressing one tagged protein form showed
             that tagged form in polysomes, with a chelator treatment ... as one
             control and an unrelated protein as another, all in U87MG glioblastoma
             cells in normal air at twenty-one per cent oxygen"
source says: all of that is the Figure 5 legend. L27 begins "FIGURE 5.: Endogenous
             RPS24 short and long transcript variants, and exogenous protein isoforms
             associate with polysomes." The record cites L27 and nothing else.
lines read: PMC7025504 L25, L27, L37, L52, L54
```
SCHEMA's rule is explicit: a caption may not be the sole anchor for a fact. This one
is fixable rather than fatal, because the body states the result twice. L25: "Indeed,
we show that the short and long mRNA variants generated by this ASE are translated and
produce RP isoforms (eS24) that associate with polysomes (Fig. 5)." L37: "We show that
both endogenous RPS24 splice variants are actively translated, and FLAG-tagged
versions of the protein isoforms incorporate into polysomes." The note's own method
citations check out: L54 gives the amino-terminal 3xFLAG constructs in U87MG and L52
the anti-FLAG and anti-beta-actin antibodies.

This is the record the note itself calls "the record the chapter needs for the claim
that both ends are made", so it is load-bearing and currently anchored where SCHEMA
forbids.

### PRO-314  the note credits the wrong group
```
note says: "with the interior insertion taken from a prior study of theirs and the
            trimerisation effect from an in-silico study they cite"
source says: L51 cites reference 47 for both statements, and reference 47 is not
            theirs. L290: "47. Moulay G. Laine J. Lemaitre M. Nakamori M. Nishino I.
            Caillol G. Mamchaoui K. Julien L. Dingli F. Loew D. Alternative splicing
            of clathrin heavy chain contributes to the switch from coated pits to
            plaques J. Cell Biol. 219 2020". None of those names appears in this
            paper's own byline at L3 (Blue, Black, Cote, Addish, Kavalipati, Lyons,
            Ezzell, Bremmer, Dominguez, Giudice).
lines read: PMC13676984 L3, L51, L290
```
Promoted verbatim, this note would put a false byline into a claim: it would say a
group established something about its own earlier work when the work is another
laboratory's. The claim itself is clean, so no gate sees this.

### PRO-318  the citation is attached to the wrong sentence
```
claim says: "the near-atomic human ribosome structure that the hypoxia laboratory
             cites for the terminus being surface-accessible"
source says: on PMC7025504 L37 the surface-accessibility clause carries no citation at
             all -- "RPS24 isoforms could produce specialized hypoxic ribosomes
             through the recruitment of different ribosome-associated proteins since
             the carboxyl terminus is accessible at the surface." The only Khatter
             citation on that line sits at the end of the *next* sentence, the
             post-translational-modification proposal: "... could modulate their
             activity and/or stability (Khatter et al. 2015)."
lines read: PMC7025504 L36, L37; 66160739 L1
```
Everything else in PRO-318 is right: the record is abstract-only, the abstract gives
"average resolution of 3.6 A, reaching 2.9 A resolution in the most stable regions",
and it names no individual ribosomal protein. But the relative clause that identifies
why the paper matters states an attribution the source does not make. PRO-304's note
carries the same error ("attributed in text to a 2015 human ribosome structure").

**And PRO-318's closing negative is contradicted inside this block.** The note ends
"Taken with PRO-303 and PRO-306 the position of this protein's variable end is, in
this corpus, unestablished by any source that can be read." P62847 L6 -- a line in a
document two of my own records cite -- lists 203 PDB entries for human eS24, with
chain ranges such as `28LN (EM, 2.70 A, AY=1-133)`, `28ZX (EM, 2.80 A, SY=1-133)` and
`4UG0 (EM, -, SY=1-133)`, beside at least one that stops short, `5A2Q (EM, 3.90 A,
Y=1-130)`. 4UG0 is the deposition of the 2015 human 80S structure. If those ranges are
observed residues, which the presence of a 1-130 entry alongside the 1-133 ones
suggests, then the corpus does hold a readable statement that the terminus is resolved.
I am not certain the range means modelled rather than mapped residues, which is why I
report this as a note to re-scope rather than as a verdict against PRO-303 or PRO-318.
A prohibition is the kind of note nobody goes back to check, so it should not stand in
this form.

### PRO-315  qualifier lost, and the lost qualifier came from a caption
```
claim says: "three pooled biological replicates per age"
source says: for the two ages whose numbers the claim quotes, the replicates were not
             pooled. L34: "n = 3 biological pooled replicates for E17.5 ..., n = 3
             biological pooled replicates for P4-5 ..., and n = 3 biological
             replicates for P14, P21, P28, P90, and P120 (each replicate was obtained
             from one gastrocnemius muscle of one animal)."
lines read: PMC13676984 L33, L34, L35, L36
```
The P90 and P120 plateau values the claim reports (69 and 66) come from ages where one
replicate is one muscle from one animal. "Pooled" is false for them and true only for
the two youngest ages. The word also comes from the figure legend, which is the only
place in the document that gives a replicate count for this experiment -- so this is a
caption fact inside a claim as well as a misread one.

The rest of PRO-315 verifies. L35: "reaching a plateau between P90 (mean PSI = 69) and
P120 (mean PSI = 66)". L33 and L36 support the species result, and L36 is the authors'
own summary wording ("microexon 33 is only included in skeletal muscles of adult rats
and mice") -- worth knowing, because L33 shows the included band is present in neonatal
mouse and rat too, at PSI below ten. One small imprecision in the note: the two
undetected human products are 198 bp and 209 bp; 51 and 62 nt are the lengths of the
sequences whose insertion they would have reflected.

### PRO-343  qualifier lost: the conclusion is attached to the wrong evidence
```
claim says: "total PKM varied about five-fold between unaffected human tissues ... and
             those authors concluded on that basis that the tissue, rather than
             whether the sample was malignant, is the prime determinant"
source says: L105 draws a different conclusion from the fold-variation. "The absolute
             values, presented here, revealed that the total (PKM1+PKM2) concentration
             varies highly between tissues, for example lung tissue contained 12.5 -
             16.0 fmol PKM/ug protein, whereas in unaffected colon tissue 70.8 -72.9
             fmol PKM/ug protein were found. This underlines the requirement of tissue
             matched controls ... Our results show that the nature of the tissue is the
             prime determinant of the expressed PKM isoform. For instance, fibroblasts
             maintained a higher relative PKM1 as other cell lines, irrespective if
             they were transformed or not."
lines read: PMC3248187 L104, L105
```
The fold-variation supports the methodological point about tissue-matched controls. The
prime-determinant conclusion rests on the relative-PKM1 observation in fibroblasts. The
record's own note has this right -- "The methodological point those authors draw from
this is that tissue-matched controls are required" -- so the claim and its note disagree
about what the five-fold figure was used for, and the claim's "on that basis" is the
version a writer would read. The "about five-fold" itself is the project's arithmetic
(70.8/12.5 = 5.7, 72.9/16.0 = 4.6), undeclared.

### PRO-285  qualifier lost, and a note that forbids a derivable statement
```
claim says: "the transcript carrying only the 22 base pair exon terminates at a stop
             codon inside that exon"
source says: L38 attaches that clause to both lysine-ending forms, not to one. "The
             difference between ex4:3 bp and ex4:22 bp lies in the presence of one
             lysine (K), and translation terminates at the stop codon found in the
             22-bp exon." Both forms include the 22-bp exon: L37 names "ex4:3 bp for
             the isoform containing both 3-bp and 22-bp exons, ex4:22 bp for the
             isoform containing only the 22-bp exon".
lines read: PMC12686416 L35, L37, L38
```
The claim reads the stop-codon clause as distinguishing the two forms when in the
source it is common to them. The distinguishing feature is the single lysine alone.

Separately, the note says "Neither states which of the two lysine-ending forms has the
extra residue, so the direction must not be asserted even though a 3 base pair exon is
one codon." That prohibition is too strong. L37's own naming makes ex4:3 bp the form
that carries an additional 3-bp exon relative to ex4:22 bp, a 3-nt in-frame insert
upstream of a shared stop can only add a residue, and PRO-048 independently records the
22-bp-containing form as three residues shorter than the all-skipped 133-aa form, which
puts ex4:22 bp at 130 and ex4:3 bp at 131. The chapter can say which form carries the
lysine in its own voice. A note that forbids a true statement is the kind nobody
re-checks.

### PRO-305  scope too wide
```
claim says: "so the claim that the chapter treats as structural is sourced in both
             papers to the same non-structural experiment"
source says: the cited document supports only its own half. L28 carries exactly one
             reference for the positional sentence, and L147 is that reference ("52
             Padron , A. , Iwasaki , S. & Ingolia , N. T . Proximity RNA Labeling by
             APEX-Seq ..."). The other paper's sourcing is on PMC7025504 L37, which
             this record does not cite.
lines read: bio_ea2f2a326e66 L28, L147; PMC7025504 L37
```
The first half is exactly right and is a good catch. The second half is a synthesis
across two documents, written inside a claim anchored to one, and it is the sentence a
chapter would lift. It belongs in the book's voice or in a record that cites both.

The note also states the opposite of the truth about a shared line: see below.

### PRO-290  qualifier lost
```
claim says: "only fourteen were alternatively spliced above the one per cent level,
             with the same authors adding that in most cases their data were not deep
             enough to be confident"
source says: on L50 the depth caveat attaches to the absence of tissue specificity in
             the other genes, not to the 14/376 count. "With the exception of RPS24,
             there does not appear to be significant tissue specificity to the
             alternative splicing, but in most cases the data is insufficiently deep
             to lead to confident conclusions."
lines read: PMC4114680 L48, L50
```
The claim's ordering puts the caveat behind the count. A writer could produce "the
authors say their count of fourteen was not deep enough to trust", which the paper does
not say. The count itself, the 376 denominator and the authors' own one per cent floor
all verify, as does the uniqueness of this gene among its family (L48: "only a single
case of tissue-specific alternative splicing").

### PRO-310  tier wrong
```
note says: "tier: isoform-resolved protein measurement by targeted mass spectrometry,
            with a tissue distribution."
```
The claim is about exon position, a premature stop codon, escape from nonsense-mediated
decay and a reading-frame consequence, read from L20 -- the closing paragraph of the
Introduction, where the authors summarise their own work (L21 is "Results"). No mass
spectrometry supports any clause of this claim, and the claim states no tissue
distribution. The evidence actually behind it is sequence arithmetic plus the
hSMG-1-inhibitor experiment at L51 to L53, neither cited here; the mass spectrometry is
PRO-311's, and the tissue distribution PRO-315's. The note's own description of the NMD
experiment is accurate (hSMG-1i against DMSO for 24 h in C2C12 myotubes, n = 3, Srsf3
exon 4 as the positive control), which makes the tier string the odd element.

One wording hazard in the claim, not a source defect: "is skipped by nonsense-mediated
decay rather than destroyed by it" can be misread as the exon being skipped. The source
says transcripts including it escape decay.

---

## Smaller findings, grouped

### Five notes are stale about their own metadata
PRO-282, PRO-296, PRO-306, PRO-308 and PRO-318 each say "Authors and journal are
RESOLVE_FROM_DOI because the abstract-only meta.json carries neither." The
`meta.json` halves are true -- I confirmed none of 186119947, 120739376, 29785618,
1000508174 or 66160739 carries an author list or a journal -- but all five source
blocks are now filled and carry `metadata_source: crossref`. The notes describe a state
the file left behind. PRO-281's note is the honest variant: it says where its values
came from.

### PRO-282's note sends a corrections pass at work already done
```
note says: "ACTION FOR THE ORCHESTRATOR: eleven existing records (PRO-052 to PRO-062)
            carry bibkey magadi2025rps24 with doi 10.1101/2025.03.28.645676, journal
            bioRxiv, year 2025."
file says: all eleven now carry doi 10.1093/brain/awag166, journal Brain, year 2026,
            bibkey magadi2025rps24. There is no bibkey collision left to resolve.
```
The claim itself is sound: 186119947 is held, its `meta.json` gives pub_year 2026 and
doi 10.1093/brain/awag166, and its abstract states the C-terminal and tissue/cell-type
clauses the claim reports.

### PRO-311 and PRO-344: claims resting on lines the record does not cite
PRO-311 cites L67 alone. L67 carries the 6.4-fold, the ~47 per cent and the ~3 per
cent, with the right denominator ("of the CLTC protein immunoprecipitated"), and the
comparison to serial dilutions of synthetic peptides. But "gastrocnemius muscle and
cardiac ventricle of postnatal day ninety mice" is on L65 and "three biological
replicates each" is on the L66 legend -- caption-only, as with PRO-315.

PRO-344 cites L101 alone. The 94 per cent and the 22 are there. The 25 that makes the
discrepancy is on L7 ("25 human malignant cancers") and L97 ("we analyzed 25 human
malignant cancers, 18 tissue-matched controls, 12 cancer cell lines, 4 non-cancer cell
lines and 6 benign oncocytomas"), neither cited. The discrepancy is real and the record
is right about it; the anchor just does not cover half the claim.

A related fact worth a note on PRO-341: the abstract rounds the same figures
differently. L7 gives "80% - 96% of PKM in colon, and 55% - 61% of PKM in bladder"
where L101 gives 79.8-96.2 and 54.7-60.6. PRO-341 correctly uses the L101 values; a
writer who checked against the abstract would find different digits and think the record
wrong.

### PRO-342 silently corrects the source's cell line
The claim says "98.9 to 99.0 per cent in A549". L100 says "A459", and the record's
audit quote preserves it byte-exact. A549 is almost certainly what was meant, but the
claim names a cell line the source does not, with nothing in the note saying so. The
other half of the claim -- "one to four per cent ... when in bladder tissue it was
closer to forty" -- is declared in the note as the researcher's own arithmetic, which is
the right disclosure; the bladder figure behind it comes from L101, a line PRO-342 does
not cite.

### PRO-309 and PRO-317: methods in notes that the cited line does not carry
PRO-309's note states "the assay is mass-spectrometry proteomics at gene level". L38
says only that the data are "transcriptomics and proteomics data from CCLE ... and CPTAC
data". The inference is reasonable and the conclusion drawn from it is important ("it
does not resolve the two ends"), but the method statement is unanchored.
PRO-317's note takes "eight replicates per condition" and "harvested five days after
seeding" from the L30 legend. Both are in the note rather than the claim, which is the
right place for them, but neither line is cited.

### PRO-308: one unsupported specificity
```
claim says: "overexpressing the short form during the same stresses"
abstract says: "RPS24 short isoform overexpression during stress impaired autophagy and
             the ability for cells to survive relative to controls"
```
"During stress", not "the same stresses". The rest verifies exactly, and the note's
independence finding is excellent and checks out word for word: the abstract itself says
"We have previously shown that a long splice variant of ribosomal protein S24 (RPS24L)
is induced ... in an autophagy-dependent manner", so this is one laboratory extending
its own result, not a second group.

### PRO-345: a missing cohort qualifier and an incomplete independence note
The figures verify on L20 and L26. What the claim does not say is what the 103 samples
are: L20 gives "postmortem dorsal anterior cingulate cortex gray matter from 56
individuals diagnosed with schizophrenia and 56 matched controls", reduced after
preprocessing to "n = 103 subjects, 53 of whom are affected by schizophrenia", measured
by TMT proteomics. For a correlation distribution this matters, because L28 shows the
case-control mean difference is one of the predictors of the strong correlations. That
is a kind 1 note: a missing fact, on a cited line, promotable.

The note's independence caveat -- that the protein estimates come from a method taking
the transcript matrix as an input -- is sound and important, but incomplete. L19, which
the record does not cite, reports the authors testing exactly that: "we evaluate
simulations in which we assume that there is no link between transcript expression
levels and protein isoform abundances (i.e. W = 0) ... even when transcripts carry no
information about protein isoforms, PAQu can still provide meaningful inference". The
note's further assertion that "their first layer regresses isoforms on transcripts" is
not on any line this record cites; it points at PRO-350 (block G), which I did not
review. I could not check that clause and say so.

### PRO-291's note misnames the duplicated line
The note says "L242 is duplicated as L311 in the same document". The duplicate of L242
is **L310**; L311 duplicates L243, which is PRO-294's line. `cat` and `grep` agree on
both numbers in this document, so this is a bookkeeping slip, not addressing drift.

### PRO-304's note is inconsistent with PRO-318
It says the 2015 structure "was not retrieved here". PRO-318, in this same block,
retrieves it as 66160739. The two notes should not disagree about whether a source is
in hand.

---

## Shared anchors

Computed per individual line across all 316 records in the file, not per `lines:`
string, and overlap tested by byte offset within the normalised line. **Every
comparable pair is disjoint. There is no double counting anywhere in this block.**
Every defect below is a declaration defect.

| doc, line | records | state |
|---|---|---|
| PMC12686416 L38 | PRO-285, PRO-309 | declared on both; offsets 125-255 and 667-833 |
| PMC4114680 L48 | PRO-289, PRO-303 | declared on both; 374-511 and 1220-1337 |
| bio_ea2f2a326e66 L51 | PRO-283, PRO-284 | declared on both, but see below |
| PMC7025504 L37 | PRO-302, PRO-304, PRO-316 | **two pairs one-sided, and a false third name** |
| PMC3248187 L101 | PRO-341, PRO-344 | **one-sided: PRO-341 does not declare it** |
| bio_0f3300f277ba L20 | PRO-345, PRO-348 | **one-sided: PRO-345 does not declare it** |
| bio_ea2f2a326e66 L242 | PRO-053, PRO-054, PRO-055, PRO-291, PRO-292, PRO-293 | **nine cross-block pairs undeclared on both sides** |
| bio_ea2f2a326e66 L28 | PRO-061, PRO-062, PRO-305 | **undeclared, and PRO-305 denies it** |

**PMC7025504 L37.** PRO-302's note says "Shares document and line L37 with PRO-304 and
PRO-305" and PRO-304's says "Shares line L37 with PRO-302 and PRO-305". PRO-305 is on a
different document (bio_ea2f2a326e66) and shares no line with either. The actual third
record on L37 is PRO-316, which declares both of them correctly and is declared by
neither. Offsets: PRO-316 at 27-151, PRO-302 at 1081-1214, PRO-304 at 1252-1364, in a
line of 1437 characters.

**bio_ea2f2a326e66 L242.** Six records on one 3,219-character paragraph, all six spans
disjoint: PRO-291 at 584-699, PRO-293 at 1075-1149, PRO-055 at 2075-2195, PRO-292 at
2713-2786, PRO-054 at 2912-2987, PRO-053 at 3121-3219. This is legitimate under the
widened rule, and it is the largest group in the chapter. But my three declare only each
other and PRO-053/054/055 declare nobody, so a reviewer meeting any of the six from the
other block cannot tell a six-way legitimate group from a double count. This is the
cross-block hole the eighth pass exists for, and it lands inside my block.

**bio_ea2f2a326e66 L28.** PRO-305's note says "Shares document with PRO-062 but not its
line." It does share its line: PRO-305 cites L28,L147 and both PRO-061 and PRO-062 cite
L28. No span overlaps, because PRO-305's quote is taken from L147, but the note asserts
the opposite of the fact and neither PRO-061 nor PRO-062 declares anything. A false
denial is worse than silence here.

**PMC3248187 L101 and bio_0f3300f277ba L20.** In both cases the other side declares the
pair (PRO-344 names PRO-341; PRO-348 names PRO-345) and mine does not. Disjoint:
PRO-344 at 177-253 against PRO-341 at 555-671; PRO-345 quotes from L26 so it holds no
span on L20 at all.

**PRO-283 / L51.** PRO-284 declares this properly ("Shares document and overlapping
line L51 with PRO-283 ... the two quote different spans"). PRO-283's side says only "The
denominator in this sentence conflicts with the figure legends; see PRO-284" -- it names
the record but not the shared line, so a reviewer arriving at PRO-283 first does not
learn there is a shared anchor to check. I count it declared, weakly.

### Captions as anchors
- **PRO-307** is the one genuine violation: its sole cited line is a figure legend and
  the body states the same result on two other lines. Needs a body anchor.
- **PRO-315** and **PRO-311** take a replicate count into the *claim* from a legend
  (L34 and L66 respectively). PRO-315's is also misread.
- **PRO-284** is not a violation. Its claim is *about* what the legends say, so the
  legend is the subject rather than a hidden source, and the record says so.
- **PRO-285** cites L35 (the Figure 1 legend) alongside L38, but every fact in the claim
  is on the body line L38, so the legend is corroborating rather than load-bearing.
- **PRO-317** and **PRO-288** take legend facts into notes only (L30 and L33), which is
  the right place for them.

---

## Preprints

27 per cent is the chapter's figure; in this block 11 of 46 records are flagged
`preprint: true`, all 11 correctly, and no unflagged record is a preprint. I checked
every `meta.json`. No PMC document here is a PMC-hosted preprint; all six carry a
journal name and a pub_year.

**Both preprint sources carry a journal DOI, and both do so legitimately.**

| record(s) | doc | `meta.json` doi | recorded doi | declared? |
|---|---|---|---|---|
| PRO-283, 284, 291-295, 305 | bio_ea2f2a326e66 | 10.1101/2025.03.28.645676 | 10.1093/brain/awag166 | yes, on every record: "The lines read were the preprint's; the citation names the version of record" |
| PRO-345 | bio_0f3300f277ba | 10.64898/2026.04.20.719668 | 10.1073/pnas.2614319123 | yes, in full |
| PRO-346 | bio_0f3300f277ba | as above | as above | **only as "preprint: true, as PRO-345"** |

PRO-346 is the thin one: a reader of that record alone does not learn that the DOI it
carries belongs to a version other than the text it quotes. Nothing in the block does
what the nine records in another chapter did, so this is a wording fix rather than a
false citation.

**The published version of the PAQu paper is held, with full text, and reproduces every
figure.** `sql` on the recorded DOI returns `PMC13598158 | pmc | Proceedings of the
National Academy of Sciences of the United States of America | 2026 |
10.1073/pnas.2614319123`. Its L44 carries 7,107; 0.067; 417; 5.9%; 19; 0.3%; 4,056;
0.087; 316 (7.8%); 3,051; 0.041; 101 (3.3%) -- identical to PRO-345 and PRO-346. Its
L106 also names the statistic the records do not: "we then calculated the Pearson
correlation, over samples, for each of the 7,107 transcript/isoform pairs", and confirms
the 103 samples. So these two records can be re-anchored on the version of record and
lose `preprint: true` entirely. The Brain version of the magadi work cannot: 186119947
is abstract-only, as PRO-282 and PRO-283 both say.

**`research/ALLOCATION.md` is out of date on both of these**, which matters because that
file is the project's register of version divergences. It lists `magadi2025rps24` among
the sources that are "preprint-only in this corpus", whose "prose must not describe them
as published" -- but every magadi record now carries the Brain DOI and the Brain
abstract is held, so it belongs in the "fifteen sources were read in one version and are
cited as another" list instead, beside `kerry2024rps24hypoxia`, which is correctly
there. And `testa2026paqu` appears in neither list, though both its records read bioRxiv
text and cite a PNAS DOI whose full text the corpus holds.

---

## Tiers

I judged the 45 existing tiers against what each source did. One is wrong and five
describe the reviewer's own activity rather than a study.

**Wrong: PRO-310**, for the reasons above -- it names targeted mass spectrometry and a
tissue distribution for a claim that rests on sequence arithmetic and an
NMD-inhibitor experiment, neither cited.

**Not a tier at all, five records.** PRO-281 and PRO-282 say "provenance check against
the published version"; PRO-306 and PRO-318 say "scoping a source that cannot be checked
further here"; PRO-305 says "provenance of a cited statement". These describe what the
researcher was doing, not what the source did. A later reviewer scoring tiers against
what the study did finds nothing to score. What the sources actually did, in each case:
PRO-281 and PRO-282 are abstracts of primary studies read as abstracts; PRO-306 is a
method-development paper read as an abstract; PRO-318 is a cryo-EM structure determination
read as an abstract; PRO-305 is a reference-list reading of one preprint's own citation.
"Read from the abstract only" is the honest form the dispatch asked for, and four of
these five would take it.

**The remaining 39 tiers are right**, and several are better than right. PRO-302's
"proposal by the authors, not a measurement" and PRO-304's "one laboratory's inference
from someone else's proximity-labelling data" are exactly the distinction the chapter
needs. PRO-293's "nomenclature statement, reported at second hand within the
reconciliation" is the correct reading of L242. PRO-313's "isoform-resolved localisation
measurement with a negative result" matches L63 precisely, and PRO-279's choice to call a
cellular migration phenotype tier 2 rather than tier 1 is defensible and explained.

**The one tier I wrote**, for PRO-346, the only record in the block without one:

```
tier: the method's developers stratifying their own isoform estimates by whether a
peptide mapped uniquely to one isoform, and comparing each subset's agreement with
transcript abundance
```

Written from L27, which reports both distributions and the authors' own reading of the
difference: "when there is greater uncertainty in how peptide abundances inform isoform
abundances, PAQu is somewhat less accurate".

## Notes the chapter will need, by SCHEMA kind

**Kind 1, a missing fact, promotable with its own anchor:**
1. PRO-345: the 103 samples are 53 schizophrenia cases and 50 controls, dorsal anterior
   cingulate cortex gray matter, TMT proteomics (bio_0f3300f277ba L20).
2. PRO-341/PRO-344: the abstract rounds the tissue percentages differently from the
   results (PMC3248187 L7 against L101).
3. PRO-316: the panel is 68 events in HEK293 at 1 per cent oxygen against normal air,
   by end-point PCR with capillary electrophoresis (PMC7025504 L21, L50).
4. PRO-311/PRO-315: the replicate structure differs by age and by experiment, and is
   given only in legends (PMC13676984 L34, L66).
5. PRO-345/PRO-346: the correlation is Pearson, stated in the published version
   (PMC13598158 L106).

**Kind 2, a rule for the prose, which can never become a claim and should instead be
designed out of the claim sentence:** PRO-285's "the direction must not be asserted",
which should be dropped because the direction is derivable; PRO-296's "the figure should
not be used"; PRO-314's warning against generalising the multiple-of-three rule, which
is right and should be obeyed by naming the exon length inside any claim sentence that
touches it; PRO-318's closing "unestablished by any source that can be read", which
needs re-scoping against P62847 L6.

**Kind 3, the project's own judgement, which the chapter must own in its own voice or
not write:** PRO-278's note on not linking a genome-wide survey to a single-gene result,
which is correctly flagged as the researcher's link; PRO-304's "this is the origin of the
sentence that PRO-062 records"; PRO-342's arithmetic on the two ranges, correctly
declared; PRO-305's "sourced in both papers to the same experiment", which is currently
inside a claim rather than a note and is the reason for that record's verdict.

## Negatives, scoped

- PMC6581197, PMC6834362 and PMC307856 -- the PMC identifiers that 33834255, 29785618
  and 120739376 carry in `meta.json` -- each returned no `L<n>:` label from
  `paperclip cat .../content.lines`. So the abstract-only declarations on PRO-279,
  PRO-306 and PRO-296 stand on what I could read. I scope this as "not readable under
  those identifiers by `cat`", not as absence: `sql ... doi` does not reach abstract-only
  records, which the `by doi` query confirmed by returning only the PNAS row for four
  DOIs.
- PRO-306's second abstract-only record of the APEX-seq paper, doc_id 36357199, is held
  and its L1 is a near-identical abstract. The note is right.
- I did not look for whether RPS24 appears in the APEX-seq proximity proteome, because
  no readable full text of that paper is held under either identifier.
- I did not review PRO-350, which PRO-345's note depends on; it is in block G.

## What I concluded and then reversed

Six, which is the part of this report I would most want checked.

1. **The tiers.** I took the dispatch at its word and began planning to write 46 tier
   strings. Grepping first showed 45 already present inside `note:`. Nothing was
   overwritten and the file was not touched. The coordinator's correction arrived after
   I had already adapted.
2. **PRO-283 and FFPE.** I expected "formalin-fixed paraffin-embedded" to have come from
   the uncited methods line L79, which would have made it a fact on an uncited line.
   Reading L51 whole shows "FFPE post-mortem brain tissue from patients with AD, HD, and
   PD" is on L51 itself. Withdrawn; PRO-283 is clean.
3. **PRO-316.** I first accepted "the five that changed" as sound 68 - 63 arithmetic on
   the cited line. Reading L21 and L22, which the record does not cite, showed the
   paper's own results text says six exceeded the threshold and its legend's categories
   total 67. That moved the verdict from ok to number wrong, and it is the one place in
   the block where a number is wrong.
4. **PRO-307.** My first note read it as possibly uncheckable -- a result that might
   exist only in a figure. L25 and L37 both state it in the body, so the defect is
   narrower and entirely fixable: the record cites the legend when the body was
   available.
5. **PRO-318.** I first took "the structure the hypoxia laboratory cites for the terminus
   being surface-accessible" as straightforwardly correct. Reading PMC7025504 L37 whole
   showed the surface-accessibility clause carries no citation and the only Khatter
   citation sits at the end of the next sentence. I then found PRO-304's note repeating
   the same error.
6. **PRO-291's duplicate line.** I accepted "L242 is duplicated as L311" and only caught
   it when a grep for the nomenclature sentence returned L242 and L310. `cat` and `grep`
   agree here, so this was the record's slip and not an addressing artefact -- the
   opposite of the failure mode the brief warns about, which is why I checked before
   moving anything.
