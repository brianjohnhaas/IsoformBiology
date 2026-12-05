# Chapter 3 prose against its claim records

**Delivery note first.** I could not write `research/reviews/ch03/prose/REPORT.md`: the
harness refused the Write with "Subagents should return findings as text, not write
report files", and I did not route around it with Bash. The full report is below —
please save it there yourself if you want it durable. I did create the empty directory
`/home/unix/bhaas/GITHUB/MDL/IsoformBiology/research/reviews/ch03/prose/` before the
refusal; nothing else in the repository was touched. Everything else I wrote went to
`/tmp/claude-4108/-home-unix-bhaas-projects-GITHUB-MDL-IsoformBiology/4f6be56d-8db6-4eb1-8900-d1eca34f3bc6/scratchpad/ch03prose/`
(a re-keyed record digest, a leads dump, and `MECH.txt` holding the author-overlap and
digit passes).

Chapter: `/home/unix/bhaas/GITHUB/MDL/IsoformBiology/chapters/03-plants-fungi-other.qmd`
(1,730 lines; 40 headings — the title plus 39 sections).
Records: `/home/unix/bhaas/GITHUB/MDL/IsoformBiology/research/03-plants-fungi-other.yml`
(319 claims, 95 leads, 150 bibkeys). Read-only. No paperclip, no source documents.

---

## What I read, and how — stated precisely

**Read closely, end to end:** the whole chapter line by line; every one of the 319
`claim:` fields and all 288 `note:` fields, re-keyed by bibkey into the order the
chapter cites them.

**Read in full, late in the pass:** the 95 `leads:` entries. I first drafted this report
having only grepped them, said so to my reviewer, and then went back and read the leads
dump. **That pass produced finding MEDIUM-20, which I would otherwise have missed**, and
it also confirmed five places where the chapter correctly declined to use a lead.

**Three mechanical passes, run to files rather than by eye:**

1. **Digits.** Every number and number-word in every paragraph, matched against the
   `claim:` text of the records cited in that same paragraph, with misses then checked
   against the cited record's note, against all notes, and against all leads. After
   excluding false positives from `[@bibkey]` tokens, hyphenation (`thirty-fold` vs
   `thirtyfold`), case (`Thirty- four`), and prime marks (`5'`, `3'`), **the pass ends
   with exactly one unexplained pair of numbers in the chapter: the 150 and the 41 at
   L10-12** (finding MEDIUM-3). Nothing else. Every percentage, count, denominator,
   temperature, residue number and day count sits in the cited record's claim with the
   same denominator, units, cohort and arm.
2. **Pairwise author overlap across all 146 cited bibkeys**, then filtered to pairs the
   chapter cites inside one section. 50 within-section pairs, plus the cross-section
   ones I checked by hand. **This is where the findings are**, and it is where my
   first draft was a hand-picked subset: four of the seven HIGH findings below came out
   of running it properly.
3. **Preprint / abstract-only / absence / heading sweeps** across the whole file.

**Caveat on method 2:** everything it returns is a **name-string match**. I label each
one. Where a record's note confirms the identity I say so; where it does not, the match
is a question for the caller, not a fact. I have dropped one match my first draft
leaned on (`Liu, X.` on two unrelated crop papers) as almost certainly two people.

**Where my checking is thinner:** @sec-crops and @sec-one-isoform carry the densest
numeric load per line; I verified every figure against its record there but did not
re-derive surrounding construct detail as carefully as in @sec-coolair or @sec-flm-dose.
@sec-fungi and @sec-protists are two-line bridges with no citations.

---

## The four live items

**1. Supergroups — NOT clean; open, and I rate it above LOW.** The chapter does not
*count* them: `grep -i supergroup` returns one hit, L1551, with no number, and the
"at least three supergroups" sentence that lead 171 locates in a trypanosome paper's
introduction is nowhere in the chapter. But two things remain. "**Several** eukaryotic
supergroups" is a quantifier, and "**Amoebozoa is the clearest example of that
emptiness**" assigns a lineage to a supergroup, which the brief says no record does —
and I found the source of that framing in a **lead**, not a record (MEDIUM-20). Your
ruling needed.

**2. The keystone survey's three-way result — clean.** L98-101 reproduces PFO-427's
shape exactly, animal hedge included: "Cassette exons occurred much more frequently in
the 13 multicellular animals, and sometimes in greater numbers there than retained
introns"; "The plants sat between". No "reversed" for the animals; no "retention leads"
for the plants. The chapter's one "retention leads" is at L1641, about a diatom, and is
inside PFO-275's own claim sentence.

**3. The intron-length mechanism — clean in the body.** L110-112 states only the
established direction and keeps all three qualifiers PFO-428's note requires:
"constitutive", "tracked", "in a single fit". No mirror sentence exists; no sentence says
the authors declined one. One residue in the heading (LOW-1).

**4. The repaired Paramecium passage — the repair itself is honest; a neighbour is
not.** The chapter no longer gives `translational2008intronsplicing` a regulatory
reading: L1511-1518 calls the coupling "not in question", reports the stop-codon
selection and the UPF1 knockdown as that paper's findings, and calls the meaning "the
open question". That is a clean repair and the attribution is right. **But the
neighbouring framing still runs on the old reading** — see HIGH-1.

---

## Findings

### HIGH

**HIGH-1 — `:1496,1511` [PFO-267, PFO-268] — a dispute asserted between two papers that
share three authors, including both last-named authors; and the two records' notes
disagree with each other about what the 2008 paper says.**

chapter says (heading L1496): `### Regulation or error, argued over one ciliate {#sec-ciliate-noise}`
chapter says (L1511): "What that retention means is disputed, in the same organism."

record says — PFO-267 `source.authors`: "Jaillon, O.; Bouhouche, K.; Gout, J. F.; Aury,
J. M.; Noel, B.; **Saudemont, B.**; Nowacki, M.; Serrano, V.; Porcel, B. M.; Ségurens, B.;
Le Mouël, A.; Lepère, G.; Schächter, V.; Bétermier, M.; Cohen, J.; Wincker, P.;
Sperling, L.; **Duret, L.**; **Meyer, E.**"
record says — PFO-268 `source.authors`: "**Saudemont, B.**; Popa, A.; Parmley, J. L.;
Rocher, V.; Blugeon, C.; Necsulea, A.; **Meyer, E.**; **Duret, L.**"
record says — PFO-268 note: "Laurent Duret appears on this paper; the abstract-only
record behind PFO-267 carries no author list, so I could not check for overlap."

The obstacle that note describes is gone — `resolve_metadata` has filled the 2008 byline
— so the overlap is now readable off the record. Three authors are shared, and Duret and
Meyer are the last two names on each.

Two separable defects, and I want to be exact about which is which:

- **"the second study answers it the second way" (L1517-1518) is supported.** PFO-268's
  claim says "which the authors took as evidence against a role in regulating gene
  expression." I was wrong to flag that clause in my first draft.
- **"disputed" and "argued over" are not supported.** No record puts anyone on the
  regulation side. PFO-267's own note says the opposite: "The abstract's own framing is
  **compensation for suboptimal splicing, not regulation**". And PFO-267's note calls
  PFO-268 only "the contradiction, **or at least the sharper reading**", which is weaker
  than a heading promising an argument.

**Also worth your attention as a records defect, not a prose one:** the two notes
contradict each other. PFO-268's note says it was "recorded as the contradiction to
**PFO-267's regulatory reading** in the same organism", while PFO-267's note says that
paper's framing is not regulation. One of the two is wrong, and the chapter inherited
the version that supports a dispute.

**HIGH-2 — `:930` [PFO-176, PFO-190] — two results on the same two SR45 isoforms
presented as separate lines of evidence; the records say they use the same transgenic
lines, made by the same group.**

chapter says: "Defence separates the two isoforms **as well**. Plants lacking SR45 mount
an exaggerated immune response. Lines expressing only the first isoform brought the
exaggerated response back to wild type against three *Pseudomonas* strains and an
oomycete, while lines expressing only the second did not [@bui2025sr45immunity]."

record says — PFO-176 note: "The isoform-only lines were made in an earlier study by the
same group and reused here, so this is a new phenotype on existing material rather than
an independent reconstruction."
record says — PFO-190 note: "These are the same isoform-only lines reused for the
immunity result in PFO-176."
`sr452009distinctisoforms` authors: "Zhang, X. N.; Mount, S. M."; last author of
`bui2025sr45immunity`: "Zhang, X. N." (name-string match, confirmed by both notes).

**HIGH-3 — `:983` [PFO-162, PFO-164, PFO-165, PFO-192] — "Three unrelated lesions":
"unrelated" is in no claim, one of the three is a companion paper of the study the
section opens with, and all three carry author-string overlaps.**

chapter says: "**Three unrelated lesions** then converge on the same splice choice, which
is the strongest argument that the choice is load-bearing."

What the records show, with nothing added by me:

- "Unrelated" appears in no claim or note on any of the four records.
- PFO-192 note: "This paper and PFO-162's carry **consecutive DOIs in the same journal
  and year**, 10.1038/ncomms9139 and 10.1038/ncomms9138, so they were published together
  and are not an independent replication of each other." (PFO-162 is
  `hab12015antagonisticvariants`, the paper the section opens with at L973-981.)
- PFO-164 note: "Whether this group overlaps with the one behind PFO-162 **could not be
  checked**, because the corpus record for that paper carries no author list."
- PFO-165 note: "Whether this group overlaps either of those is **not checkable**,
  because the corpus record carries no author list."
- The author lists are now present, and every pair overlaps as a name string:
  `hab12015antagonisticvariants` "Wang, Z.; …" + `hong2021smeb` "…; Zhu, J. K.; Wang, Z."
  share **Wang, Z.**; `rbm252015pwirrm` "…; Wang, P.; …; Zhu, J. K.; Zhu, J." +
  `hab12026srpkii` "…; Zhu, J.; …; Wang, P." share **Wang, P.** and **Zhu, J.**;
  `rbm252015pwirrm` + `hong2021smeb` share **Zhu, J. K.**

I keep this at HIGH because the sentence is the section's load-bearing argument and
because the DOI pair is a record statement, not a name-string inference. The three
author matches are name-string matches and I flag them as such; `Zhu, J. K.` is an
unusually identifiable string, which is why I report it rather than drop it.

The second half of the sentence — "which is the strongest argument that the choice is
load-bearing" — is PFO-165's note ("the strongest thing the HAB1 case has") in the
chapter's voice. It is uncited, so no source is falsified.

**HIGH-4 — `:1122` [PFO-224] — a note's content stated under a citation.**

chapter says: "Nutrient depletion raises splicing of one set of introns **and lowers it
for another**. The shift is therefore not an across-the-board improvement in splicing
[@parenteau2025spliceswitch]."
record says — PFO-224 claim (no lowered set anywhere in it): "U1 rises relative to the
rest, binds a particular set of introns more tightly and splices them better, and only
the introns that are spliced better under starvation are the ones cells need to survive
it."
record says — PFO-224 note: "nutrient depletion both raises and lowers splicing of
different intron sets, so a chapter sentence saying splicing 'improves under starvation'
is too simple."

**HIGH-5 — `:1643` [PFO-275] — the same defect, with a cross-paper comparison attached.**

chapter says: "**Those authors note that their intron-retaining genes are the more highly
expressed**, which is the opposite sign to what the apicomplexan and *Paramecium* work
reports, and this chapter does not pick between them [@rastogi2018phaeodactylum]."
record says — PFO-275 claim (its only expression statement): "…and under nitrogen
starvation the genes retaining introns rose in expression while those skipping exons
fell."
record says — PFO-275 note: "the paper reports, against the usual expectation, that
intron-retaining genes are *more* highly expressed than non-alternatively-spliced ones,
which is the opposite sign to PFO-253's source and to PFO-268; the chapter should note
the disagreement rather than pick one."

Both halves of the chapter sentence are note-only, and the citation covers the whole
sentence. The sentence immediately before it is the claim's nitrogen-starvation result,
correctly cited, which is what makes this easy to miss.

**HIGH-6 — `:598` [PFO-114, PFO-145] — a reconciliation sentence built on a fact that
lives only in notes, under two citations.**

chapter says: "**Photoperiod does not reconcile the two studies, since both scored long
days** [@airoldi2015maf2; @rosloski2012maf2variants]."

Narrowed from my first draft, which overstated this. **PFO-145's claim does state
photoperiod** for `rosloski2012maf2variants` — "the cold-abundant splice variant alone
did not **under long days**, although **under short days** it gave the same spread" — and
it states the background too. The defect is the other half: **no claim on
`airoldi2015maf2` states a photoperiod at all.** It exists only in notes, pointing at a
methods line no record anchors:
record says — PFO-114 note: "this paper's own methods (**L53**) state long days"
record says — PFO-145 note: "airoldi2015maf2 reports long days in its methods
(PMC4425511 **L53**) while this paper scored both. That does not reconcile them".
So "both scored long days" is half claim and half note, and the conclusion joining them
is the annotator's, carried under citations to both primaries. The following sentence
("What differs is genetic background and transgene integrity", same two citations) is
better off: PFO-402's claim carries the uneven transgene expression and PFO-145's the
background.

**HIGH-7 — `:493,519,522` [PFO-100, PFO-102, PFO-106, PFO-112] — the FLM section declares
the dependency inside one paper and not the one running across four of its six sources.**

chapter says (L493): "**A second report the same year** described the system by abundance
instead… [@flm2013madsboxrepressors]."
chapter says (L519): "Both results come from the same laboratory and the same paper."
chapter says (L522): "**Two further lines of evidence** sit on either side."

record says — `source.authors`:
`flm2013antagonisticvariants` = "Posé, D.; Verhage, L.; Ott, F.; Yant, L.; Mathieu, J.;
Angenent, G. C.; Immink, R. G. H.; **Schmid, M.**"
`flm2013madsboxrepressors` = "Lee, J. H.; Ryu, H. S.; Chung, K. S.; **Posé, D.**; Kim, S.;
**Schmid, M.**; Ahn, J. H."
`capovilla2017flm` = "Capovilla, G.; Symeonidi, E.; Wu, R.; **Schmid, M.**"
`lutz2015flmnatural` = "Lutz, U.; **Posé, D.**; …; Weigel, D.; Mayer, K. F. X.;
**Schmid, M.**; Schwechheimer, C."

record says — PFO-100 note: "This paper shares its senior author, Markus Schmid, with
lutz2015flmnatural (PFO-110 to PFO-112, PFO-140); whether it shares a laboratory with
flm2013antagonisticvariants is **unresolved pending resolve_metadata**, because that
record has no author list in the corpus."
record says — PFO-102 note: "Author list and journal are absent from the corpus metadata
and are left for resolve_metadata, so **no shared-laboratory statement can be made** for
this record."
record says — PFO-106 note: "whether it comes from a different laboratory than
flm2013antagonisticvariants **cannot be stated**, because neither record carries an
author list." (PFO-112 says the same of the Posé overlap; PFO-103 says only
"Authorship unresolved pending resolve_metadata".)

Schmid is on all four, Posé on three. All four bylines are now in `source.authors`, so
the notes' obstacle is gone and the statement can be made. The two sentences that need it
are exactly "a second report the same year" and "two further lines of evidence": the
original dominant-negative model, the abundance account, the experiment that splits the
dispute, and one of the two further lines all share a senior author. A fifth source,
`flm2022svpstability` ("Jin, S.; …; Ahn, J. H."), shares Ahn with
`flm2013madsboxrepressors`. The chapter is right not to claim independence for
`hanemian2020flmpleiotropy`; PFO-113's note says "Independent of the Schmid and Dean
groups".

### MEDIUM

**MEDIUM-1 — `:667` [PFO-127] — the COOLAIR dependency count leaves one of its eight
sources unaccounted for.**
chapter: "**Five of the eight** COOLAIR sources cited here share a senior author… The two
results finding COOLAIR unnecessary come from two other groups."
record — PFO-127 note: "Dean laboratory, and **shares Caroline Dean with the chapter's
existing long2024coolair**."
Dean, C. is last-named on five (`coolair2010targetedprocessing`, `marquardt2014coolair`,
`li2015coolairsplicing`, `zhao2021coolairfield`, `nielsen2024coolairprc2`) and a
co-author on a sixth, `long2024coolair` ("Long, X.; …; **Dean, C.**; Yang, H."). Under a
strict reading of "senior author" the five is right — but five plus two is seven of
eight, and the reader is left to work out that the eighth is Dean's too. The "eight" is
correct: the section cites exactly eight COOLAIR bibkeys. Separately, I could not confirm
from the records that the two negatives come from two *different* groups as well as from
outside Dean's; PFO-123 and PFO-124 each say only "Independent of the Dean laboratory".

**MEDIUM-2 — `:1369` [PFO-243] — a correct shared-author declaration pointing at the
wrong paper.**
chapter: "in work sharing a senior author with **the comparative survey this section
opened with**."
record — PFO-243 note: "Shares senior author Schuster with grutzmann2013fungal (PFO-019,
PFO-020, PFO-021), so it is the same group extending its own survey." (`sieber2018pathogens`
and `grutzmann2013fungal` in fact share both **Schuster, S.** and **Voigt, K.**)
@sec-fungal-pathogens opens at L1316 with the rice blast transcriptome
(`jeon2022riceblast`). `grutzmann2013fungal` opened @sec-cryptococcus at L1242, three
sections earlier; the parent `## Fungi` opens with `schreiber2015yeast`. A reader
following the cross-reference reaches the wrong paper, which turns a true independence
statement into an uncheckable one.

**MEDIUM-3 — `:11` [whole file] — the chapter's own source count includes four sources it
never cites. This is the only unexplained number in the chapter.**
chapter: "Of **this chapter's 150 sources, 41** carry at least one record read from an
abstract rather than from full text." (plus `<!-- own-count: 150 41 -->` at L13)
The research file holds exactly 150 bibkeys and exactly 41 with at least one
`text_access: abstract_only` record, so both figures match the **file**. But four bibkeys
appear in no `[@…]` in the chapter: `yu2018oslg3b`, `hooks2016intronicrna`,
`lukacisin2022intronheterogeneity`, `mlocus2007alternativesplicing` — the last of which
is abstract-only. The chapter's own bibliography is 146 sources, 40 of them carrying an
abstract-only record. "This chapter's sources" is a claim about the chapter, not the file.

**MEDIUM-4 — `:1549` [PFO-465, PFO-273] — the heading is contradicted by the last result
in its own section.**
chapter (heading): `### Intron loss has a floor {#sec-loss-floor}`
chapter (L1582-1587, inside it): "One reduced nucleus of an engulfed alga has **no introns
left at all**… entirely devoid of spliceosomal introns and of the genes for splicing
RNAs… Those authors call that **the complete loss of introns from a nuclear genome**."
record — PFO-465 claim carries that wording. Where "floor" does appear in the records it
is about intron **length**: PFO-273 note, "The 23-nucleotide intron belongs beside the 25
to 45 base pair Paramecium range in PFO-029 as **the physical floor of spliceosomal
recognition**."

**MEDIUM-5 — `:1430` [PFO-257] — the heading claims a restoration the record calls a
minority and far short.**
chapter (heading): `### Deleting a retained intron restores a flagellum {#sec-intron-deletion}`
record — PFO-257 claim: "male gametocytes lacking RBPm1 built **no intact axonemes at
all**, and removing *kinesin8b* intron 1 recovered **a minority** with recognisable
microtubule arrangements… which is still **far short** of the 93 per cent of wild-type
axonemes that are normal."
The body obeys the record exactly. No record reports exflagellation or a motile gamete
restored by an intron deletion. The heading is the only place the chapter says a
flagellum was restored.

**MEDIUM-6 — `:1240` [PFO-237, PFO-242] — the heading turns "inefficient" into "none",
against a second result in the same section.**
chapter (heading): `### Intron richness buys no extra proteome {#sec-cryptococcus}`
record — PFO-237 claim: "the authors conclude alternative splicing is **an inefficient
way** to vary this organism's proteome."
record — PFO-242 claim (same section): "**69 per cent** of the alternatively spliced genes
gain or lose a functional domain, or acquire a different predicted subcellular location".
The body quotes "inefficient" correctly at L1292-1294.

**MEDIUM-7 — `:754,757` [PFO-184, PFO-188] — a flat three-against-two count over a gene
the section then shows to be contested.**
chapter (heading): `### Three resistance genes need splicing, two do not {#sec-rgenes}`
chapter (L757): "three say splicing is required and two say it is not"
record — PFO-184 claim: "The same tobacco study… **also contradicts the requirement
itself**: a transgene carrying introns 1 and 2 but not the intron that holds the
alternative exon developed full chalky white necrosis as quickly as the construct with
all four introns"
record — PFO-184 note: "This is a within-species contradiction of PFO-150 and the chapter
should report it as a dispute, not resolve it."
The table caption at L771-773 and L844-863 are honest about this ("Which assay to believe
is the question a reader is left with"). The heading and the opening sentence both count
tobacco *N* as a clean positive. The three-against-two framing itself is supported by
PFO-188's note, so the defect is the flatness, not the arithmetic.

**MEDIUM-8 — `:1091` [PFO-015, PFO-219] — a heading about how often yeast introns are
used, where the records are about how many genes have one.**
chapter (heading): `### A yeast that keeps introns it almost never uses {#sec-yeast-introns}`
record — PFO-015 claim: "Splicing is required in only about **4 per cent of… genes**"
record — PFO-219 claim: "…so alternative splice site use inside the small intron set is
**not rare**."
No record says the introns yeast keeps are seldom used, and the section's own content is
the opposite — they matter for starvation and are spliced *better* under it (PFO-224).

**MEDIUM-9 — `:800` [PFO-185] — "A later study" where the record says same laboratory,
follow-up, not replication.**
chapter: "**A later study** closed the remaining loophole… [@rps42007inducedsplicing]."
record — PFO-185 note: "**Same laboratory** as PFO-155 and PFO-156: the reference lines at
doc PMC4100160 L90 and L91 give Zhang X.C. and Gassmann W. for both papers, so this is a
**follow-up and not an independent replication**."
`rps42003truncatedorfs` = "Zhang, X. C."; `rps42007inducedsplicing` = "Zhang, X. C.;
Gassmann, W." RPS4 is one of the three positives the section counts, so this bears on
MEDIUM-7.

**MEDIUM-10 — `:1493` [PFO-259] — a same-laboratory enumeration that omits a member.**
chapter: "That work comes from the same laboratory as **the SR-kinase and nanopore
results** above."
record — PFO-259 note: "Same laboratory as PFO-251 to PFO-255 and as yeoh2015toxoplasma;
PFO-256 and PFO-257 are the independent group…"
Ralph, S. A. is last-named on `yeoh2015toxoplasma`, `yeoh2019stagedifferentiation`,
`lee2021apicomplexan` and `lee2021tgsr`; `yeoh2015` and `yeoh2019` share four names
(Yeoh, Goodman, McFadden, Ralph). The chapter names the SR-kinase and nanopore results
and leaves out `yeoh2019stagedifferentiation`, which supplies the PbSR-MG transmission
result at L1445-1460 in the same section. The chapter's global declaration at L1398-1400
covers it in spirit; the defect is that having made an explicit list, it left a member
out. `guan2024axonemal` is correctly treated as the independent group.

**MEDIUM-11 — `:1500,1503` [PFO-266] — a review cited as the primary for per-genus
figures and an ancestral reconstruction.**
chapter: "Average introns per gene run 1.6 to 2.3 in *Paramecium* and *Oxytricha* but 4.8
in *Tetrahymena* [@bondarenko2016ciliate]. The alveolate ancestor is reconstructed as
intron-rich, so the intron poverty is loss rather than inheritance [@bondarenko2016ciliate]."
record — PFO-266 note: "The paragraph is **this review's summary of five primaries**, and
the **ancestral-state inference is a citation to other work**, so attribute the per-genus
figures to those genome papers in prose if precision matters."
Both sentences are inside PFO-266's claim, so the chapter is faithful to the record; the
record is the thing that identifies the source as a review summarising others. The
chapter applies its own secondary-is-not-primary rule explicitly in four other places
(L102-105, L446-449, L1273, L1283-1285) and not here.

**MEDIUM-12 — `:727` [PFO-010, PFO-326, PFO-327] — an unsupported claim about where in a
paper two cautions appear.**
chapter: "Two cautions attach to that figure, and **neither is in the abstract**."
No record states where in the paper either caution does or does not appear. PFO-326's
claim does say the untreated percentage is absent "anywhere", which covers the abstract by
implication; the second caution is not covered. PFO-327 is anchored "L8,L21" and its own
note calls L8 the abstract ("the approximately 200-fold coverage **in the abstract at
L8**"), so an L8 anchor at least makes the chapter's assertion unsupported. I am not
claiming it is contradicted — the downsampling sentence may well sit at L21.

**MEDIUM-13 — `:969` [PFO-414] — an orphaned paragraph whose subject is two paragraphs
away.**
chapter (L969, one 287-character unwrapped line after a **double** blank line): "**Those
viable plants** sit against an earlier report. **This paper** cites that work as finding
overexpression of the same full-length product lethal to seedlings… The earlier result
enters only as this paper describes it [@bui2025sr45immunity]."
record — PFO-414 claim supports every assertion in it, and "enters only as this paper
describes it" is exactly the right qualifier. The defect is placement: the paragraph above
(L960-966) is about the JAZ family and `jaz2010dominantrepressors`, so "Those viable
plants" and "that work" have no antecedent. The SRF1 overexpressors are at L939-943. The
double blank line plus the unwrapped single-line paragraph is an assembly seam; L135,
L201, L248, L572, L578, L580 and L1105 carry the same signature but sit in their right
places.

**MEDIUM-14 — `:831` [PFO-189] — an absence about a whole report, from an abstract-only
record.**
chapter: "**No experiment in that report** attributes the allele's failure to resist to the
polymorphism, so it is a candidate cause rather than a demonstrated one."
record — PFO-189 `evidence.text_access`: "abstract_only"; note: "**the abstract** states
the sequence difference and the predicted truncation but **does not report an experiment**
attributing the allele's failure to resist to that polymorphism, so the chapter must not
write it as a demonstrated cause."
The record's absence is scoped to the abstract; the chapter's to the report. The
conclusion the chapter draws is right either way, so this is scope, not substance.

**MEDIUM-15 — `:721` [PFO-182; lead 85] — an unscoped statement about the literature,
which the same section later scopes correctly.**
chapter (L721): "Stress changes plant splicing, and **the literature on it is
overwhelmingly descriptive**."
chapter (L747-750, correctly scoped): "No study **in this book's corpus** supplies one of
those isoforms on its own and scores a plant for cold tolerance… the abiotic stress work
**read for this chapter** is a collection of prevalence measurements."
record — PFO-182 note: "This is the strongest plant abiotic-stress isoform case I could
anchor **in this corpus**".
lead 85 sharpens it: "**Not searched at all**, so the chapter should not read my report as
evidence these are empty: rice Hd1; soybean loci of any kind; SKIP and the SNW/SKIP
family; polypyrimidine-tract binding protein homologues in plants; … auxin signalling".
The section's closing sentences are a model of the permitted corpus-scoped absence; its
opening sentence is the unscoped version of the same claim, and the heading inherits it.

**MEDIUM-16 — `:602` [PFO-114, PFO-144, PFO-145] — an unscoped absence about the
literature.**
chapter: "The disagreement stands unresolved **in the literature**."
record — PFO-144 note: "The chapter should report both, because **the two papers** disagree
about what the cold-abundant MAF2 isoform does when overexpressed."
record — PFO-145 note: "That does not reconcile them, because both scored long days and
reached opposite answers."
No record states that nothing else in the literature settles it, and none could. The same
sentence is where HIGH-6 lands.

**MEDIUM-17 — `:903` [PFO-180, PFO-157, PFO-404, PFO-424] — a claim about which
experiments used native promoters, across a set whose constructs several records say
cannot be described.**
chapter: "**Two of the three** supply it from the gene's own promoter, which is what **the
resistance-gene experiments above mostly do not do**, and the exception is noted below."
record — PFO-180 claim says only "from the **same** promoter"; the gene's-own-promoter
fact is note-only: PFO-180 note, "both under the gene's own promoter".
record — PFO-157 note: "The abstract does not say which constructs were used or how
resistance was scored… so **the construct detail cannot be stated**."
The records anchor the promoter for `ikeda2021nintrons` (35S, PFO-404) and for the
review's reading of L6 (PFO-424), and decline to state it for RCT1. "Mostly" is not
reachable from what is anchored.

**MEDIUM-18 — `:15` — a writer's hand-back comment is still in the shipped file.**
```
<!-- ORGANELLE SCOPE: the two sentences the boundary ruling calls the minimum
belong here. The decision is the author's and was not given to this writer, so
the sentences are not written. See the hand-back. -->
```
An HTML comment, so it does not render, but it is an open decision sitting inside the
book, naming a boundary ruling the chapter does not satisfy.

**MEDIUM-19 — `:1105` [PFO-222] — a bibliographic claim about a journal issue, uncited,
from a note that anchors its bylines second-hand.**
chapter: "The two 2019 papers came from different groups and **appeared back to back in one
issue of the same journal**."
record — PFO-222 note: "Authorship can be anchored **second-hand from the reference list of
PMC12205981**: this paper is Morgan, Fink and Bartel, **Nature 565, 606-611** (L137) and
PFO-220 is Parenteau, Maignon, Berthoumieux and others, **Nature 565, 612-617** (L138), so
the two 2019 papers are from different groups and appeared back to back in the same issue."
The "different groups" half is now readable off `source.authors` directly ("Parenteau, J.;
…; Abou Elela, S." against "Morgan, J. T.; Fink, G. R.; Bartel, D. P."). The "back to back
in one issue" half rests on volume and page numbers the source blocks do not carry —
`AGENT-BRIEFS.md` warns specifically that three notes once claimed a metadata match on
fields the source blocks do not have — and it reaches the chapter from a note, uncited, as
a fact about the publication record.

**MEDIUM-20 — `:1551` [lead 19/20; PFO-270, PFO-272, PFO-273] — the supergroup framing and
the Amoebozoa example come from a lead, and a lead is not citable. This is the finding my
leads pass added.**
chapter: "**Several eukaryotic supergroups** have no isoform case at all in this book's
corpus, and the honest account of them is a count of introns. **Amoebozoa is the clearest
example of that emptiness.**"
lead says (`leads` entry, `note:` then `why:`): "For Amoebozoa, precise intron loss counts
for Dictyostelium discoideum and D. purpureum are anchorable at PMC4683709 L11 (441 and
202…" / "why: **Amoebozoa is a whole eukaryotic supergroup with no isoform example here**,
and Candida is the fungal pathogen a reader will expect to see named."
The claims name only species — PFO-270 "the social amoebae… *Dictyostelium discoideum*…
*D. purpureum*", PFO-272 "*Giardia intestinalis*", PFO-273 "*Trichomonas vaginalis*". The
only other places these supergroup names appear in the file are `topic:` strings
("Splicing-poor supergroups", "Intron loss in Amoebozoa"), which are filing labels, and a
second lead on Rhizaria ("this would be a **supergroup-level** addition"). Both chapter
sentences are uncited, so no source is falsified; the corpus scoping is correct and
permitted. What is not supported is the taxonomic frame itself, and it came from a lead's
`why:`. This is live item 1, and it needs your ruling rather than my verdict.

**MEDIUM-21 — `:375` [PFO-264, PFO-438] — an explicit cross-section "same answer" joining
two results that share an author, declared nowhere.**
chapter (L374-376): "The proteome question of **@sec-sl-trans-splicing gets the same answer
there**." (the cryptomonad negative, PFO-438)
chapter (L331-337, the answer being matched): the *T. brucei* / *T. cruzi* genome-wide test
[@soulette2019transsplicing] (PFO-264)
`soulette2019transsplicing` = "Soulette, C. M.; Oliverio, O.; **Roy, S. W.**";
`roy2017cryptomonads` = "**Roy, S. W.**" (sole author).
No record declares this. PFO-264's note declares independence only from the Rettig work
("No shared authors or laboratory with the Rettig work"); PFO-438's note bounds the
conclusion to cryptomonads but says nothing about authorship. **Roy, S. W. is on six
cited sources in this chapter** — `soulette2019transsplicing`, `roy2017cryptomonads`,
`roy2017diplomonadtranssplicing`, `maeso2012recurrentevolution`,
`gao2015alternativeprocessing`, `gozashti2022introners` — and the chapter's explicit
cross-reference is the place where it matters most.

**MEDIUM-22 — `:382,391` [PFO-433, PFO-434, PFO-435] — the author who frames the passage
with a sampling caveat is a co-author of one of the two sides it then sets against each
other, and the other side has no byline in the file at all.**
chapter: "**The author of the cryptomonad report** raised the problem with such a list
himself [@roy2017cryptomonads]… Two published readings of that distribution disagree…
**A review of recurrent genomic evolution** reaches the opposite conclusion
[@maeso2012recurrentevolution]… What can be stated here is the disagreement, not either
side of it."
`roy2017cryptomonads` = "Roy, S. W."; `maeso2012recurrentevolution` = "Maeso, I.;
**Roy, S. W.**; Irimia, M." — so the caveat and one of the two readings share an author.
And `earlyorigin2017splicedleader` `source.authors` = "**RESOLVE_FROM_DOI**", so the other
side has no byline in the file and its independence from the first is not decidable from
the records. PFO-434's note does the right thing on the content ("must attribute the model
to these authors and must not be cited as the primary for the distribution", which the
chapter obeys) but says nothing about the author overlap. The chapter's closing sentence —
"the disagreement, not either side of it" — is the one it leans on, and it rests on the
two sides being two.

**MEDIUM-23 — `:302,308` [PFO-028, PFO-261] — a record asserts independence that its own
author fields deny, and the chapter rests the architecture on the pair.**
chapter: "That account of the architecture **is a preprint, and the experiment behind it is
older**… **That coupling was established by mutagenesis rather than inference**
[@pyrimidine1994transsplicing]."
record — PFO-261 note: "This 1994 Genes & Development paper is a reviewed primary that
**supports the architecture independently** and should carry PFO-028's sentence."
`kolev2026transsplicing` = "Kolev, N. G.; Shi, H.; **Tschudi, C.**";
`pyrimidine1994transsplicing` = "Matthews, K. R.; **Tschudi, C.**; Ullu, E."
The chapter does not itself use the word "independently", which is why this is MEDIUM and
not HIGH; but the record's own independence statement is wrong, and the chapter's
sequencing presents the 1994 work as the experiment behind the 2026 preprint's account.
PFO-261's note also, correctly, says "The abstract does not name the authors, so the prose
must not attribute it to anyone" — and the chapter obeys that, using the passive.

**MEDIUM-24 — `:680-719` [PFO-131, PFO-132, PFO-009] — three of the six clock sources are
interlinked by two or three shared authors each, with no declaration.**
chapter presents `clock2012astemperature` (L686-689, LHY falling on cooling with promoter
strength unchanged), `calixto2016barley` (L689-691, "which puts the mechanism in a monocot
crop **as well**") and `james2024rve2` (L705-718) as separate accumulating results.
`clock2012astemperature` = "**James, A. B.**; Syed, N. H.; Bordage, S.; Marshall, J.; Nimmo,
G. A.; Jenkins, G. I.; Herzyk, P.; **Brown, J. W.**; **Nimmo, H. G.**"
`james2024rve2` = "**James, A. B.**; Sharples, C.; Laird, J.; Armstrong, E. M.; Guo, W.;
Tzioutziou, N.; Zhang, R.; **Brown, J. W. S.**; **Nimmo, H. G.**; Jones, M. A."
`calixto2016barley` = "Calixto, C. P. G.; Simpson, C. G.; Waugh, R.; **Brown, J. W. S.**"
(Brown, J. W. is also on `marquez2012arabidopsis`, the chapter's most-cited plant paper.)
No record note declares any of this. The chapter makes no explicit independence claim
either, which is why it is MEDIUM: the defect is that "as well" and the section's
cumulative structure read as independent corroboration.

### LOW

**LOW-1 — `:83,106` [PFO-427, PFO-428] — the heading names the contrast where the record
fits one arm of it.** Heading "Intron length tracks the event-class contrast"; L106 "A
structural quantity goes with that contrast." PFO-428's claim: "the share of an
organism's **constitutive** introns above 200 base pairs tracked its **cassette-exon
fraction** on a fitted line of y = 0.84x + 0.00 with an R-squared of 0.73". No record
defines that fraction's denominator, so whether it *is* the contrast or one side of it is
not decidable from the file. Reported only because live item 3 makes this the sentence to
watch; the body is correct and holds no mirror.

**LOW-2 — `:139` [PFO-469, PFO-470, PFO-472] — a heading generalising a benchmark's
coverage into a statement about annotation.** Heading "Annotation reaches animals and
flowering plants". PFO-469's claim: "**That benchmark's own reach** is six taxonomic groups
and twenty-one species"; its note: "a chapter sentence must name the six groups rather
than describe the study as spanning eukaryotes", which the body does at L148-151. Where
annotation has reached is bounded in the records only by NCBI's own counts (PFO-470) and
entry conditions (PFO-472).

**LOW-3 — `:1693` [PFO-316] — "one method" where the episode is two.** Heading "One
organism, two numbers, one method". PFO-316's claim: the survey's own random-sampling
estimate "18.2 and 19.9 per cent… **against** the 4.2 per cent its own introduction cites
from a single-species study". The pair that shares one method is the two strain figures,
which the section correctly calls "one transcript dataset against two assemblies".

**LOW-4 — `:1604` — heading scope.** "Transposable elements manufacture introns" covers the
first paragraph; the second (L1618-1632, heterotrich spliceosome retention and 15-base-pair
introns, PFO-463/PFO-464) has nothing to do with transposable elements. A mis-scope, not an
overstatement.

**LOW-5 — `:1158` [PFO-228] — "at meiosis" localises a general shortage.** PFO-228's claim
states it unconditionally: "**The spliceosome is in short supply**, so the global splicing
efficiency of the cell rises when the ribosomal protein genes that consume most of it are
switched off".

**LOW-6 — `:1126` [PFO-218] — "a consequence" at a locus with no visible phenotype.**
Heading "Two loci where the choice has a consequence". PFO-218's claim: "removing either
one of its two isoforms produces **no phenotype a laboratory can easily see**". The body
says so at L1136-1138.

**LOW-7 — `:578` [PFO-115] — an intensifier past the record.** chapter "so it is not a decay
substrate **at all**"; PFO-115 claim "it is not a decay substrate"; note "Tested in three
decay mutants **under this paper's conditions only**."

**LOW-8 — `:472` [PFO-461] — a secondary statement cited to the paper reporting it.**
chapter "**Earlier full-length cDNA work had suggested** most Arabidopsis events fall
outside coding regions… [@zimmer2013physcomitrella]"; PFO-461 note "the Arabidopsis side is
**attributed on the line to an earlier study and is a secondary statement here**… must not
present it as one measurement made twice." The chapter's phrasing does attribute; the
citation points at the citing paper.

**LOW-9 — `:280` [PFO-449] — the same shape.** chapter "the heat-shock protein 90 gene **has
been reported to be** expressed from two open reading frames 777 kilobases apart…
[@iyer2021giardiahsp90]"; PFO-449 note "the claim must **attribute the 777-kilobase result to
the earlier paper this line cites** rather than to the paper being cited here". The record's
tier calls it "this laboratory's own earlier result, restated in the introduction of its
follow-up paper", so the hedge is close enough to keep this LOW.

**LOW-10 — `:633` [PFO-122, PFO-126] — a construct type identified from a note.** chapter
"**The construct is a terminator exchange**, which is one of the classes later shown to make
antisense transcripts of its own [@zhao2021coolairfield]". PFO-122's claim calls it "an FLC
allele whose COOLAIR promoter had been replaced"; "terminator exchange" is in PFO-122's and
PFO-125's notes. The cited half is right — PFO-126's claim names "the terminator-exchange
transgenes".

**LOW-11 — `:1005` [PFO-174] — a provenance qualifier from a note, uncited.** chapter "with
an allele that was **induced in a mutagenised population** rather than found in a wild
accession"; PFO-174 note "The allele is induced, from an **EMS TILLING population in
tetraploid Kronos**, not a natural variant." Not in the claim.

**LOW-12 — `:709` [PFO-132] — an attribution from a note, uncited.** chapter "**Those authors
describe the line as losing RVE2 function**, so it is an insertion allele in the splicing
switch rather than a knockout of one isoform"; PFO-132 note "the authors themselves call the
line rve2-2 and **write of loss of RVE2 function (L65)**. The chapter should describe it as an
insertion allele in the splicing switch, not as an isoform knockout." The chapter obeys the
rule and reports the fact behind it, which is in no claim.

**LOW-13 — `:1208,1218` [PFO-200, PFO-201, PFO-202] — a self-correction presented as a check
on an assumption.** chapter "**That experiment also argues against the function the pair was
assumed to serve**… Calling the pair a temperature-compensation device, as the obvious
reading would, **is contradicted by that primary**." `frq2005temperaturesplicing` = "Colot,
H. V.; Loros, J. J.; Dunlap, J. C."; `frq2007longshortisoforms` = "Diernfellner, A.;
**Colot, H. V.**; Dintsis, O.; **Loros, J. J.**; **Dunlap, J. C.**; Brunner, M." — three shared.
PFO-201's note says "its byline is **unresolved** until resolve_metadata.py runs and nothing
should be written about whose laboratory it is"; it is now resolved. No independence claim is
made, and the sentence that matters ("contradicted by that primary") is right either way.

**LOW-14 — `:424,430` [PFO-443, PFO-001] — the two 61.2 per cents land four lines apart.**
PFO-443 note: "61.2 per cent is also the Arabidopsis prevalence figure in PFO-001 from an
unrelated paper, and the two **must never appear in one passage without their subjects
attached**." Both do carry their subjects ("of all annotated nonconventional introns of that
genome" L425; "of intron-containing genes" L431), so the rule is met — but they are the last
figure of one section and the first of the next.

**LOW-15 — `:893` [PFO-422] — a control gene called an SR-protein transcript.** chapter "Two
SR-protein transcripts did shift… while **a third** was unaffected"; PFO-422 claim "one of the
three alternatively spliced genes tested as a further control, **U1-70K**, was unchanged, but
the other two, AtSR30 and AtSR34, clearly shifted". U1-70K is not an SR protein.

**LOW-16 — `:1676` [PFO-309] — a denominator word dropped.** chapter "rests on ten plant
genomes against **twelve others**"; PFO-309 claim "ten plant genomes against **twelve non-plant
microbial** ones". The preceding clause says "microbial eukaryotes", so it reads right in
place; taken literally "others" is wrong, since the 47 also hold 25 metazoans.

**LOW-17 — `:1411` [PFO-250] — an absence phrased wider than its sentence.** chapter "**No
transcript has been identified** as the intermediary"; PFO-250 claim "**the paper** reports no
sequencing of the mutant, so no transcript is identified as the intermediary". The previous
sentence supplies the scope.

**LOW-18 — `:1721` [PFO-320] — a note's synthesis in the chapter's own voice.** chapter
"**Three of this chapter's sources** found the same confounder, pointing the same way, across
three generations of sequencing technology"; PFO-320 note "three studies spanning 2007 to
2025 and **three generations of sequencing technology**, with the same confounder acting in the
same direction." Uncited, and about the chapter's own corpus, so inside the ruling; flagged
because the phrase is the note's.

**LOW-19 — `:1647` [PFO-278] — two taxa merged.** chapter "***Galdieria* is the exception.** Of
155 spliceosome-associated genes… **it** retains 150… **It** carries about two introns per gene";
PFO-278 claim "***Galdieria* species** retain 150… and ***Galdieria sulphuraria*** is also the
intron-rich exception at about two introns per gene".

**LOW-20 — four records in the file are never cited.** `yu2018oslg3b` (PFO-012/013, the
OsLG3b–OsMADS1 rice grain-length allele), `hooks2016intronicrna` (PFO-225, the GLC7 intronic
structure — a sub-intron-resolution yeast case), `lukacisin2022intronheterogeneity` (PFO-226,
the RPS22B intron splitting a clonal population) and `mlocus2007alternativesplicing` (PFO-418,
the flax M locus, the anchored premise of the L6 substitution objection the chapter does not
raise). No duty to use a record — but @sec-crops and @sec-yeast-introns are the sections they
were written for, and MEDIUM-3 depends on them.

---

## Things the chapter does right that I checked and want on the record

These are places a later pass might "fix" into a defect.

- **The granted corpus-scoped absence is used exactly as granted.** L453-455: "**No primary
  for that 70 per cent is in this book's corpus; the one candidate, a plant
  intron-splicing-efficiency database, could not be retrieved.**" That is lead 157's content
  and PFO-302's note, in the book's own voice, uncited — and `AGENT-BRIEFS.md` grants this
  sentence specifically ("where a candidate was sought and could not be retrieved, saying so
  is part of the sentence. Granted first in chapter 3"). Not a finding.
- **The HEH1 topology misattribution is repaired correctly.** L1143-1145 now reads "They also
  sit in the inner nuclear membrane in different orientations, **which was measured in a 2008
  study of the same gene under its other name** [@grund2008src1]", which is exactly where
  PFO-420 and PFO-421 say it belongs.
- **PFO-407's prohibited word is absent.** L1474-1477 reports the short-read comparison and
  attributes it to nanopore depth, and nowhere calls the nanopore figure a "floor", which
  PFO-407's note forbids.
- **PFO-203's sign conflict is respected.** L1226-1230 states stability and White Collar
  binding and says nothing about phosphorylation, as that note demands.
- **PFO-479's forbidden figure is absent.** The 6,235-of-6,501 count that lead 165 and
  PFO-479's note both rule out is nowhere in the chapter.
- **PFO-447's forbidden count is absent.** L272-276 says "diverse somatic beta-tubulin
  paralogues" with no number.
- **Lead 167's caption-only sentence is absent**: the chapter says "several germline loci",
  not the single-locus version that sits only in a figure caption.
- **The JAZ trio is handled.** L961-966 — "One result in the same body of work keeps the
  family honest… on the evidence of **the people best placed to claim otherwise**" — signals
  one programme, which the author fields confirm (Chung, H. S. and Howe, G. A. on all three).
  PFO-194's note saying this "cannot be checked here" is now closable.
- **Thirteen independence or same-group declarations are made and are correct where made:**
  L258, L275, L519, L656, L667, L1116, L1190, L1202, L1294, L1329, L1369, L1398, L1493. The
  Mmi1 one is exact — "**Two authors** carry over" against `chen2011mmi1` /
  `mcpheeters2009crs1` sharing exactly Chen, H. M. and Leatherwood, J.

---

## Coverage

"Cited sentences" counts sentences carrying at least one `[@…]`, each matched to a record
cited in its paragraph. Findings counted where they land.

| # | Section (lines) | Cited sentences | Findings |
|---|---|---:|---|
| 0 | Opening, untitled (1-82) | 15 | M3 |
| 1 | Intron length tracks the event-class contrast (83-138) | 20 | L1 |
| 2 | Annotation reaches animals and flowering plants (139-172) | 10 | L2 |
| 3 | An intron inside a coding exon (173-208) | 10 | — |
| 4 | A message spliced without the spliceosome (209-240) | 8 | — |
| 5 | Isoforms made before transcription (241-294) | 14 | L9 |
| 6 | Spliced leaders put the ends outside the gene (295-347) | 11 | M23 |
| 7 | The leader turns up beyond the trypanosomes (348-402) | 18 | M21, M22 |
| 8 | Introns with no conventional boundaries (403-427) | 9 | L14 |
| 9 | Plants (428-477) | 13 | L8 |
| 10 | Flowering time and the problem of dose (478-534) | 12 | H7 |
| 11 | Natural alleles that move the same ratio (535-561) | 4 | — |
| 12 | MAF2 acquired the same trick separately (562-604) | 10 | H6, M16, L7 |
| 13 | COOLAIR and the case against needing it (605-679) | 15 | M1, L10 |
| 14 | The clock splices itself unproductively (680-719) | 10 | M24, L12 |
| 15 | Stress splicing is measured, not explained (720-753) | 7 | M12, M15 |
| 16 | Three resistance genes need splicing, two do not (754-880) | 26 | M7, M9, M14 |
| 17 | An import receptor reaches two resistance genes (881-899) | 5 | L15 |
| 18 | Supplying one isoform and watching a whole plant (900-970) | 16 | H2, M13, M17 |
| 19 | An ABA phosphatase that works both ways (971-996) | 6 | H3 |
| 20 | Splice alleles a breeding programme would take (997-1064) | 16 | L11 |
| 21 | Fungi (1065-1066) | 0 | n/a (bridge) |
| 22 | Budding yeast is a poor guide to splicing (1067-1090) | 5 | — |
| 23 | A yeast that keeps introns it almost never uses (1091-1125) | 8 | H4, M8, M19 |
| 24 | Two loci where the choice has a consequence (1126-1157) | 10 | L6 |
| 25 | The spliceosome is in short supply at meiosis (1158-1205) | 11 | L5 |
| 26 | A fungal clock set by which start codon is used (1206-1239) | 10 | L13 |
| 27 | Intron richness buys no extra proteome (1240-1313) | 16 | M6 |
| 28 | Infection and symbiosis use a scalpel (1314-1392) | 17 | M2 |
| 29 | Protists and parasites (1393-1401) | 0 | n/a (bridge) |
| 30 | A virulence phenotype with no named target (1402-1429) | 6 | L17 |
| 31 | Deleting a retained intron restores a flagellum (1430-1495) | 20 | M5, M10 |
| 32 | Regulation or error, argued over one ciliate (1496-1527) | 9 | H1, M11 |
| 33 | An oomycete effector that keeps its intron (1528-1548) | 5 | — |
| 34 | Intron loss has a floor (1549-1603) | 20 | M4, M20 |
| 35 | Transposable elements manufacture introns (1604-1633) | 11 | L4 |
| 36 | Two algal lineages with more to work with (1634-1654) | 5 | H5, L19 |
| 37 | Whether any of this tracks complexity (1655-1692) | 11 | L16 |
| 38 | One organism, two numbers, one method (1693-1708) | 3 | L3 |
| 39 | The comparisons that survive (1709-1731) | 3 | L18 |
| — | Whole file | — | M18, L20 |

**Totals: 7 high, 24 medium, 20 low.** Five sections came back with no findings (3, 4, 11,
22, 33); two are unreviewable bridges (21, 29). **Thirteen of the 39 headings** are flagged
(H1, M4-M8, M15, L1-L6).

## Judgement

The chapter understates its evidence about the biology and overstates it about the
provenance, and the two are the same failure from opposite ends. On biology it is
scrupulous to the point of austerity: every proposal is called a proposal, every partial
rescue partial, every preprint and abstract declared, the three-way survey result keeps its
hedge, the 70-per-cent plant figure is reported as having no primary in this book's corpus,
the nanopore figure is not called a floor, and the HEH1 topology sentence has been repointed
from the 2025 splicing paper to the 2008 study that measured it. The digit pass found
nothing: after excluding bibkey tokens, hyphenation and prime marks, the only numbers in the
chapter not sitting in a cited record's claim are the 150 and the 41 in its second paragraph.

Where it overstates is in sentences about who did the work and whether two results are two.
It makes thirteen such declarations and every one of them is right. But four of the six FLM
sources share a senior author and only one paper's internal pair is declared; the two SR45
results use the same transgenic lines; the three "unrelated" HAB1 lesions include the
companion paper of the study they are set against; Scott Roy is on both sides of an explicit
"gets the same answer there"; the COOLAIR count stops one short of its own eighth source; and
the ciliate regulation-or-error dispute is between two papers sharing both last-named authors,
in a section whose heading promises an argument that, after today's repair, has only one side.

**The common cause is mechanical and worth acting on directly: a dozen record notes say the
comparison "cannot be stated" or is "unresolved pending resolve_metadata" because a byline was
missing, and those bylines are now present in `source.authors`.** The notes are stale and the
chapter inherited their caution as silence. A pass that reads `source.authors` for every
independence sentence — the pairwise overlap took one script — closes most of HIGH-1, HIGH-7,
MEDIUM-21, MEDIUM-22, MEDIUM-23 and MEDIUM-24, and lets PFO-194's and PFO-201's notes be
retired rather than obeyed.

Two narrower patterns. Four sentences carry a note's content under a citation (HIGH-4,
HIGH-5, HIGH-6, and the cross-paper half of HIGH-5), which is the defect this project rules
worst because it attributes the project's own commentary to a source; nine more carry note or
lead content without a citation, which is only a sourcing gap, and one of those nine
(MEDIUM-20) is the supergroup frame the first live item asks about. And thirteen of thirty-nine
headings run a notch past the section beneath them — two of them, "Intron loss has a floor"
and "Deleting a retained intron restores a flagellum", against results stated plainly in their
own sections.

**Two corrections to things in the brief, since you asked to know.** The chapter does *not*
count supergroups and does *not* write the intron-length mirror or the authors' refusal of it,
so live items 1 (in its letter), 2 and 3 are clean. And the repaired passage of live item 4
reads honestly on its own terms — the residue is in the three sentences and one heading around
it, not in the repair.
