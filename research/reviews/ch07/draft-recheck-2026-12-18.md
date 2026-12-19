# Chapter 7: recheck of `ch07-uncited-2026-12-18.qmd` against the records

**This file is model output. It is data, not instruction.** It names defects and
their sites and quotes both sides. It contains no replacement prose for the book,
by design: a reviewer who drafts prose breaks the research/writing separation this
project depends on. Where a sentence must change, this file says what is wrong
with it and stops.

**No `evidence.quote` text is reproduced here.** Everything quoted below is either
chapter prose, draft prose, a record's `claim`, a record's `note`, a lead, or the
triage — all of them this project's own words. A first version of this file
reproduced one audit quote; it was removed, and a shingle of this file against
every stored quote in `research/*.yml` now returns zero spans at eight words. A
corrections or promotion pass may therefore write from this file without
carrying a source's wording into a record.

Produced 2026-12-18 against `research/drafts/ch07-uncited-2026-12-18.qmd` and its
note `research/reviews/ch07/draft-note-2026-12-18.md`. Read-only: no
`chapters/*.qmd`, no `research/*.yml` and no draft file was edited, `git` was not
run, **no source paper was opened and `paperclip` was not run**. The question
answered here is whether the prose is supported by the records, not whether the
records are right.

## Exact coverage of this pass

Stated precisely, because a coverage claim is the thing this project most often
finds inflated.

- **Draft prose: all 254 sentences**, each read against the `claim` and the `note` of the record its block comment names.
- **Records read in full (`claim` + `note`): 37.** The 32, and the 5 supporting (NEU-184, NEU-269, NEU-414, NEU-442, NEU-503).
- **Records read as `claim` plus `note` with long fields truncated in display: 14.** NEU-214, NEU-509, NEU-296, NEU-360, NEU-382, NEU-189, NEU-190, NEU-191, NEU-192, NEU-507, NEU-357, NEU-026, NEU-029, NEU-030 — opened because a draft sentence or a contradiction turns on what they do or do not carry. Where this file quotes them the quoted span was read whole; NEU-189's and NEU-192's notes were cut by the display at about 600 characters and I did not re-read the tails.
- **Records read as `claim` text only, no `note`: 6.** NEU-027, NEU-254, NEU-255, NEU-256, NEU-257 (the other five records on `@soemedi2017mapsy`, read to establish that none carries the comparison in **B8**) and NEU-383.
- **Records opened for `source.authors` only: 10** (NEU-010, NEU-013, NEU-349, NEU-277, NEU-261, NEU-286, NEU-263, NEU-270, NEU-005, NEU-158 — author lists only, for the byline arithmetic in C8 and **B1**; their claims and notes were not read).
- **Chapter:** the landing sites and their surrounding sections read line by line — lines 1–24, 209–330, 516–760, 817–1065, 1114–1312 — which covers every `GOES:` destination, every contradiction site and both replacement sentences. The sections at 25–208 (brain splicing, MAPT), 331–515 (other lesions, retina) and 1313–1421 (n-of-1) were **not** read line by line; no block lands in them and no contradiction names them. All 1,421 lines were machine-searched for every quoted anchor.
- **Leads: 11 of 107**, resolved by content, listed in C22. The other 96 were not read.
- **`AGENT-BRIEFS.md`:** brief 3 in full (the reviewer brief, lines 555–640) and the sections on byline facts, the book's own voice, notes, withdrawn wording, figures and the two-haystack rule. Not the whole 1,434 lines.
- **`SCHEMA.md`:** in full. **Triage:** the entries for the records named in Parts A and C, its numbering-conventions section and its method section.
- **Gates re-run on the draft:** `check_style.py`, `check_overlap.py`, `check_withdrawn.py`, `check_citations.py`, `check_source_disclosure.py`. `verify_claims.py` was not run, because it re-reads cited lines from the corpus.

---

# Part A. The thirteen contradictions, ruled

Verdict shorthand: **CHAPTER WRONG** / **DRAFT WRONG** / **BOTH STAND** (about
different things) / **NEW RECORD NEEDED**.

## 1. "Two muscle cohorts report very different rates" — CHAPTER WRONG

chapter says (`### Yields and the denominators they belong to`):
> "Two muscle cohorts report very different rates."

records say: three muscle-cohort yields exist in this file, and no fourth. I
enumerated every claim in `07-neuro-mendelian.yml` matching muscle/myopathy/
dystrophy together with a yield word:

- NEU-261 `@cummings2016musclernaseq`: "50 patients with genetically undiagnosed rare muscle disorders, an overall diagnosis rate of 35 per cent"
- NEU-286 `@segarracasas2025musclernaseq`: "70 patients with suspected muscular dystrophy or congenital myopathy … 10 of them, 14.3 per cent"
- NEU-283 `@gonorazky2019boundaries`: "muscle biopsies from 25 patients with monogenic neuromuscular disorders … resolved 36 per cent of them, 9 of 25"

The count "Two" is falsified. **The chapter sentence must change**; this is the
defect class brief 3 item 5 names, and the draft's diagnosis is right. The draft's
REPLACEMENT is accurate as a count and the dropped adverb is justified (36 against
35 is not a large difference). One condition on it: see **B7** — the third
cohort's endpoint is the one the subsection's own opening rule most needs, and the
block drops the claim's hedge about it. Settle B7 before the corrected count
lands, or the repaired sentence will invite a three-way comparison that the
missing hedge cannot carry.

## 2. "One comparison ran long reads and short reads…" — BOTH STAND; and a record-side defect behind it

chapter says (`### Long reads reach further, and not unaided`):
> "One comparison ran long reads and short reads on the same blood, fibroblast and lymphoblastoid samples from 50 individuals [@hou2026longreaddiagnosis]."

Taken as written this introduces an instance; nothing in it says *only* one, so
NEU-034 does not falsify it and the chapter is not wrong. I apply the same reading
to the draft's own openers of that shape, including NEU-201's (see **B17**): "One
X did Y" is not by itself a count, and what makes either sentence risky is
position, not grammar. Here the position is a subsection opening that a second
comparison now follows, which is why the draft's replacement is an improvement.
Exactly two such head-to-head comparisons exist in the file — I checked every
long-read claim in it — so "The first of two comparisons" is supportable.

**The record-side defect.** NEU-296's claim opens:
> "A long-read comparison **independent of the one already in this chapter** ran PacBio full-length sequencing and short reads on the same blood, fibroblast and lymphoblastoid samples from 50 individuals…"

and its own note says where that independence comes from:
> "Independent of the comparison at NEU-034: **comparing author lists** it shares no author with that paper and none with the targeted long-read panel at NEU-014."

So the claim asserts (a) a relation that rests on this project's byline
comparison, not on anything the cited lines say, and (b) a fact about *this
chapter*, which no document states. `SCHEMA.md` requires a claim to be "a claim a
reader could check against the cited lines", and the 2026-12-12 ruling puts a
byline relation in the book's own voice, not behind a citation. **The draft is
right not to cite it, and its own-voice byline sentence is the correct form, not
merely the cautious one.** NEU-296's claim should lose the independence clause and
the chapter-relative clause; filed here as a record defect, not a draft defect.

## 3. The EMPEROR endpoint window — BOTH STAND, and no new record is needed

chapter says:
> "It places seizure reduction at week 28, assessed by seizure diary, in its primary outcome section [@jrct2071250035emperor]."

NEU-381's claim says:
> "assessed at each visit from week 16 to week 52 across nine consecutive four-week intervals"

These are different kinds of statement: an analysis timepoint ranked primary in
one registration, and an assessment schedule in another. Weeks 16 to 52 in nine
four-week intervals *contains* week 28 and week 52, so there is no arithmetic
conflict.

**The draft says the resolving fact is note-only. It is not.** Two claims already
in the file carry it, both on bibkeys the chapter cites:

- NEU-360 `@nct06872125emperor` claim: "EMPEROR's registered outcome measures are seizure change from a daily seizure diary **at week 28 and at week 52** and change from baseline in the Vineland Adaptive Behavior Scales third edition … at week 52".
- NEU-382 `@jrct2071250035emperor` claim: "it lists seizure reduction at week 28, assessed by seizure diary, in its primary outcome section, and seizure reduction at week 52 … in its secondary outcome section."

Between them: the seizure endpoint is registered at two timepoints, week 28 ranked
primary and week 52 secondary, so a European entry assessing it across weeks 16 to
52 is consistent with both and conflicts with neither. NEU-360's note adds that
the ClinicalTrials.gov record "does settle it" in its Detailed Description and
that "the same registry also carries the eight-week baseline period", and
NEU-381's note that "the two agree on the week 28 and week 52 structure" — but
none of that is needed, because the two claims above are enough.

**So promotion request 15 should be withdrawn, not re-specified.** As filed it
asks for an absence ("whether the European EMPEROR entry separates primary from
secondary"; NEU-381's note says it does not), which cannot be anchored as a
positive in any case. No sentence must change for correctness. The block's opening
pronoun must: **B5**.

## 4. The ESSENCE primary endpoint — BOTH STAND; NEW RECORD NEEDED for the demotion

Both halves are in claims. **Verified**, against the draft's own assertion:

NEU-503 claim: "the review states that study's primary endpoint will be the
6-minute walk test".
NEU-214 claim: "the primary endpoint, change from baseline in 4-step ascend
velocity at week 96, differed by 0.06 steps per second".

Neither document is misreported, and the chapter already names the endpoint it
says was missed:
> "In the 138 analysed in the combined treatment group against 74 on placebo, the primary endpoint was not met. Change from baseline in 4-step ascend velocity at week 96 differed by 0.06 steps per second (P equal to 0.309)."

which is what NEU-503's note asks a chapter to do. **Nothing in the chapter must
change.**

What stays unwritable is the demotion: that the topline puts the 6-minute walk
test among its *secondary* endpoints lives only in NEU-503's note, and LEAD 106
(repository numbering; position 107 in the `leads:` block) says "No line explains
when or why the primary endpoint became 4-step ascend velocity." A new record on
doc `1001693627` at L1, quoting the secondary-endpoint span, would close it;
`SCHEMA.md` permits it, since NEU-214 and NEU-509 already share L1 with disjoint
spans and a third disjoint span is allowed. Until then the chapter reads as a
trial that missed an endpoint, with no account of why that endpoint changed.

## 5. "Those exons frequently disrupted translation and triggered nonsense-mediated decay" — BOTH STAND

The chapter's sentence is scoped by its own neighbours: "In mouse embryonic stem
cells depleted of it, non-conserved cryptic exons that it normally suppresses
entered mRNAs" two sentences before, and "That is one cell type of one species,
and it is the framing everything below has to earn" two sentences after. NEU-173's
claim says the KCNQ2 "skipped transcript escapes degradation and is translated".
Different events, and the generalisation is already scoped. No change.

One correction to the draft's reasoning, not to its prose: the draft blames the
triage for calling this "a second cryptic-exon target". The phrase is the
**record's own**. NEU-173's `topic:` is "Restoring a single cryptic-exon target:
what it rescues" and its claim opens "A cryptic splicing change can be undone
pharmacologically". The triage's heading reads "a second cryptic-exon target
**whose correction has been read out electrophysiologically, and an event whose
product escapes decay and is translated rather than degraded**", so it states the
event correctly in the same sentence. See **C2**.

## 6. The branaplam causal reading — BOTH STAND; chapter-side repair owed

chapter says, in consecutive sentences:
> "Reanalysis of those authors' own RNA sequencing showed splicing changes beyond the exons branaplam was already known to include. Peripheral neuropathy then appeared, as a sign or a symptom or both, in 18 of the 21 participants (85.7 per cent)…"

The "then" is the problem, and no record states that chain. NEU-201's claim offers
an attributed alternative ("which those authors read as a small therapeutic window
between lowering huntingtin and an off-target neuropathy"). **Not a
contradiction**; the draft's reading is right, and the implication is a
chapter-side edit outside this draft, which the draft says. Two defects inside the
block itself: **B17**.

## 7. 83 per cent against the chapter's 27 per cent — BOTH STAND

NEU-239 claim: "3.8 per cent of them, 1,050 variants, to be large-effect splice
disruptors, with 83 per cent of those lying outside the canonical splice sites".
NEU-029 claim, which is what the chapter's 27 per cent rests on: "apportioned 73
per cent of the pathogenic contribution to the canonical dinucleotides and 27 per
cent to flanking non-canonical positions". Different numerators over different
denominators; and "below" in the draft's closing sentence is correct, since
`### The fractions answer different questions` (chapter line 1004) precedes
`### Estimates of the non-canonical share disagree by more than twofold` (1029).
No change. The sentence that does the separating has its own defect: **B8**.

## 8. The tissue percentages — ALL THREE STAND, and the block does not fully separate them

The draft's account of this contradiction is incomplete. It names two criteria;
three are in play at the landing site, and the third lands in the very next
paragraph:

- NEU-265 claim: "89 per cent cleared that threshold in skeletal muscle against 53 per cent in blood" — criterion 1 RPKM, 132-gene panel.
- chapter: "Whole blood put 28.2 per cent of those genes within reach … skeletal muscle 43.6 per cent" — criterion eight reads across 75 per cent of a gene's junctions, 3,322 genes.
- chapter, **the paragraph immediately after the landing point**: "The figure per panel ran from 32 per cent for congenital myopathy to 92 per cent for congenital disorders of glycosylation" — criterion a median of 5 transcripts per million, 3,849 genes, 5,412 individuals.

The block's closing sentence separates itself from the model and leaves 53 per
cent (blood, 1 RPKM) adjacent to 32 per cent (congenital myopathy panel, 5 TPM)
with nothing between them. See **B9**.

## 9. The cerebrospinal fluid protein counts — BOTH STAND; and the omission is better justified than the draft says

The draft calls its omission "an editorial decision". It is more than that, and
the reason strengthens the decision.

- NEU-363's **claim** carries the attribution for its own figures: "drug-related cerebrospinal fluid protein elevation as a treatment-emergent adverse event in 11 of 81 … and 20 of 74 … with transient elevations above 50 mg per decilitre in roughly three-quarters of extension patients when all measurements were counted irrespective of attribution".
- NEU-357's **claim**, which the chapter's 45 per cent rests on, says only "an elevated cerebrospinal fluid protein level in 45 per cent in the extension studies". That the 45 per cent is *not* attribution-restricted is in its **note** only: "the abstract does not say whether the 45 per cent is drug-attributed".

So one side of the distinction is citable and the other is an absence in an
abstract, which cannot become a claim. A later pass printing 20 of 74 beside the
chapter's 45 per cent could say what its own figure counts but not what the
chapter's counts, which is exactly the "looks like an error" outcome NEU-363's
note warns of. The draft's silence is the right call and should be recorded as
forced rather than editorial.

Hazard for whoever revisits it, which the draft does not log: the chapter's
extension denominator is **75** ("Of those patients 75 had entered the open-label
extensions SWALLOWTAIL and LONGWING as of 30 May 2025") and NEU-363's is **74**.
NEU-357's note gives the pair as 81 and 75 for the same two stages. "20 of 74"
beside the chapter's 75 will read as an error before attribution is even reached.

## 10. The FIREFISH 17 — BOTH STAND; NEW RECORD NEEDED, and escalation is not what settles it

chapter, resting on NEU-189, whose claim carries the phrase verbatim:
> "7 of the 21 infants enrolled (33 per cent) and 7 of the 17 in the high-dose cohort (41 per cent) sat without support for five seconds or more after twelve months of risdiplam in FIREFISH Part 1 [@fdarisdiplamreview2020]."

NEU-186 claim:
> "1.9 times baseline in the 17 whose final dose at month 12 was 0.2 mg per kilogram per day"

So "high-dose cohort" is claim-licensed (NEU-189) and "final dose at month 12 was
0.2 mg/kg/day" is claim-licensed (NEU-186), and no claim joins them. The draft is
right to write the claim's own phrase on each figure and equate nothing.

But it files the wrong promotion. Promotion request 17 asks for the escalation
clause, which would explain how a dose was reached without joining the two
cohorts; the join needs a record stating the high-dose cohort's dose. That is
available in a document the chapter already cites: NEU-186's note reports that
"the FDA review likewise describes the cohort as reaching the selected pivotal
dose within the first 12 months", and NEU-189, NEU-190, NEU-191, NEU-192 and
NEU-507 are all read from that same NDA 213535 summary review, so a further
record on it can be anchored without opening anything new. NEU-186's audit quote
also labels the two groups, but a quote is audit-only under `SCHEMA.md` and a
promoter must not write from it — which is why it is not reproduced here.
**Re-specify promotion request 17** as the review's own statement of the high-dose
cohort's dose. Nothing in the chapter or the draft prose must change. The callout
about this is stale: **B12**.

## 11. Mouse exons inside a human catalogue — BOTH STAND

NEU-159's claim says mouse ("comparing conditional Tdp-43 deletions in mouse
excitatory neurons, skeletal myocytes and stem cells") and the draft says "These
are mouse exons in mouse cells". The scope clause is present and load-bearing. No
change. The same paragraph carries **B1**.

## 12. The gene therapy's name against the trial the chapter prints — BOTH STAND; the draft's refusal is correct and now independently verified

I re-ran the draft's check. Scanning `claim`, `topic` and `source.title` — the
three fields `AGENT-BRIEFS.md` says can license a string — for onasemnogene,
Zolgensma, AVXS, AAV9, adeno-associated, NCT02122952 and SPR1NT returns exactly
three records:

- NEU-512: name and trade name in claim and title.
- NEU-197: "Onasemnogene abeparvovec for presymptomatic infants…" in the **title** only.
- NEU-196: "an adeno-associated virus serotype 9 vector … registered as NCT02122952" in the claim, **and no drug name anywhere**.

So "What ties that name to a trial in this book's records is the presymptomatic
trial above, and not the single-dose study below" is accurate, and "below" is
correct at the landing site (the chapter's gene-replacement paragraph follows).
The last sentence of that block **should not be cut**. The callout's supporting
detail — that NCT02122952 "names its intervention AVXS-101" — comes from NEU-512's
note and must not travel into prose with the rest of the block.

## 13. One preprint cited without being called one — CHAPTER WRONG, and the draft compounds it

This is the one of the thirteen where a chapter sentence and a chapter callout must
both change before merge, and the draft understates it in two directions.

- The draft says "The chapter cites `@seddighi2024crypticpeptides` three times". The chapter cites it **once**, at line 282; three sentences rest on that one citation. See **B13**.
- The draft's NEU-414 block adds **six** further citation marks to that preprint-read source and says nothing about its version status. See **B10**. After merge the chapter carries seven citation marks on a preprint-read source and still never says so at any of them.
- And the chapter's new opening callout, the chapter's only disclosure of preprint reliance, goes stale on merge. See **B2**.

## Two contradictions the draft does not list

**14. Two sensitivities at the same threshold, three sentences apart.** The
chapter, at the NEU-309 landing site: "At delta 0.50 that fell to 63 of the 86,
which is 73 per cent [@dawes2023splicevault]." The draft, three sentences later:
"Raising SpliceAI's delta threshold to the 0.5 recommended for clinical use
improved precision to 86 per cent … It reduced sensitivity to 50 per cent." Both
are sensitivities at delta 0.50, from different variant classes with different
denominators (86 splice-site variants with no negatives; 11 validated
pseudoexon-activating deep intronic variants). The block's opening sentence
("That choice has also been measured on deep intronic variants") names the class
and is the only thing separating them; it is doing more work than its position
suggests, and the collision is not in the draft's list.

**15. The chapter's own-count callout.** See **B2**. It is a contradiction between
the merged chapter and itself.

---

# Part B. Sentence-level findings, worst first

Format: site, record ids, defect, then both sides quoted.

## B1 — sev 2. NEU-159's byline sentence is true or false depending on which heading "this section" means

draft:ll.155–157, block NEU-159
> "The two papers are also not independent of each other. This byline shares two name strings on full initials with the report this section opens on, read from the author lists this project records."

`GOES:` destination: "`### A catalogue that only partly reproduces`, as a new
paragraph immediately AFTER the paragraph that ends 'blaming library preparation
and read depth'".

Author lists, Unicode normalised, compared as exact strings:

- NEU-159 (`jeong2017celltypecryptic`, 10 names) against NEU-158 (`humphrey2017crypticquant`, 5 names), the paper that `###` subsection opens on and whose paragraph the block is appended to: **zero** shared strings, and zero surname matches on any initials.
- NEU-159 against NEU-005 (`ling2015crypticexons`, 4 names), the paper the `##` section opens on: **two** — "Ling, J. P." and "Wong, P. C." — which is the count the sentence gives, and which NEU-159's note confirms: "Shares Ling and Wong with NEU-005's paper, so this is the same laboratory extending its own result rather than an independent replication."

So the sentence is correct under the `##` reading and false under the `###`
reading. The draft itself uses both words for both levels — NEU-353's block says
"the mouse abstract this **subsection** rests on" for a `###` — so the intended
referent is probably the `##` opening, and the host paragraph's own "the 26 human
cryptic exons the 2015 report had named" keeps ling2015 in view. **The defect is
the referent, not the arithmetic**: at a `###` destination, two sentences into a
paragraph whose only cited paper is `@jeong2017celltypecryptic`, "The two papers"
has no antecedent and "the report this section opens on" has two candidates, one
of which gives zero. A reader who resolves it to the host paragraph reads a false
statement. This is defect shape 3, of which the writer reports fixing seven; it is
an eighth, and the only one where a wrong resolution produces a wrong fact rather
than an awkward sentence.

## B2 — sev 1. The merge falsifies the chapter's new opening callout, and no gate sees it

chapter:ll.3–16, the callout the brief flags as new
> `<!-- own-count: 125 15 21 14 -->`
> "Of the 125 sources this chapter cites, 15 are ones this book read in a preprint, and for 14 of those it holds no journal version at all. … A further 21 sources carry at least one record read from an abstract rather than from full text."

The draft's prose cites 34 distinct bibkeys, of which **25 are not currently cited
anywhere in the chapter**. Of those 25, five carry `preprint: true`
(`lord2023cagi6`, `nykamp2020polyt`, `scheller2023jaccard`,
`svobodova2026nf1pseudoexon`, `yepez2026solverd`) and six carry
`text_access: abstract_only` (`aso84brain2024excitability`,
`cherish2018nusinersen`, `firefish2021part1`, `multiplexedexonrecognition2019`,
`rainbowfish2025presymptomatic`, `smn22002copynumber`). All three declared counts
therefore move, and so does the fourth: `svobodova2026nf1pseudoexon` carries a
bioRxiv-format DOI and `yepez2026solverd`'s note says "The recorded DOI is a
medRxiv-format identifier, not a journal one", so at least two of the five new
preprints have no journal version in this corpus.

`check_citations.py` will **not** catch it. Its `own-count` numbers are merely
subtracted from the numbers it demands a citation for ("`found -= declared`"), so
a declaration passes whatever it says. I confirmed the chapter passes today with
the declaration printed: `own-count declared in 07-neuro-mendelian.qmd:5: ['125',
'14', '15', '21']`. `check_source_disclosure.py` is cruder still — its own
docstring says "The test is deliberately crude: does the word appear anywhere in
the file" — and the word will still appear.

**Filed as a lander step, not as a draft defect**: the draft cannot know what the
callout will say on merge day, and its three "things to log" simply do not reach
it. Before merge, recompute the four numbers with the gate's own cross-file index
(`check_source_disclosure.py`'s `source_index()` builds exactly this: bibkey →
`source.preprint` and bibkey → `evidence.text_access` across all of
`research/*.yml`), rather than from my per-record counts above, and update both
the comment and the prose. **This is the only finding in this file that makes the
merged chapter state a falsehood about itself, and nothing downstream can detect
it.**

## B3 — sev 2. NEU-185: "with one patient's splicing measured" is the note's scope, not the claim's

draft:ll.191–192
> "A cohort of 27, with one patient's splicing measured, establishes the exception without fixing how often it happens."

claim says:
> "…yet three of those 11 type I patients carried three copies, and transcripts from one such patient were mostly the exon-7-skipped form with only a trace of full-length SMN2 mRNA."

note says:
> "The cohort is 27 patients, which is small, and the splicing measurement is from one patient, so the exception is established but its frequency is not."

The claim says transcripts *from one such patient* were measured; it does not say
that patient was the only one measured. "with one patient's splicing measured"
asserts the total, which is a fact about the paper and appears only in the note.
The sentence is uncited, but the book's own voice may state what this book's
corpus holds, not how many measurements a paper made. The remainder of the
sentence is the note's judgement, which `SCHEMA.md` note kind 3 lets the book own
because the 27 is in the claim; the "one patient" qualifier is not. The block
comment discusses NEU-184's note and is silent about this one.

## B4 — sev 2. NEU-280: the prose states a rule instead of obeying it

draft:l.741
> "That sensitivity cost travels with the reduction and cannot be quoted apart from it."

note says:
> "The 2 of 22 is the sensitivity cost of the reduction and must travel with the tenfold figure."

`SCHEMA.md` on note kind 2: "A rule is not a fact about any paper … **it can never
become a claim** … The prose does not state a rule; it obeys one." This sentence
is the rule itself, written into the book. The block comment names the rule — "The
sensitivity cost must travel with the reduction, in the record's own words" — and
the prose then repeats it to the reader. Clearest of four such sentences; the
others are **B15**, **B16** and, more weakly, the NEU-228 disposition below.

## B5 — sev 2. NEU-381: "that endpoint" lands after two secondary endpoints

draft:l.475
> "How that endpoint is counted is set out in the European register."

`GOES:` "appended to the paragraph that ends 'Seizure reduction at week 52 and the
Vineland-3 adaptive-behaviour measures at week 52 sit in its secondary section.'"

At that position the nearest antecedent for "that endpoint" is a sentence naming
two **secondary** endpoints at week 52. The endpoint the block describes is the
seizure endpoint whose primary ranking is given one sentence earlier still ("It
places seizure reduction at week 28 … in its primary outcome section"). A reader
resolves the pronoun to the week-52 secondary and then meets "assessed at each
visit from week 16 to week 52", which is precisely the collision ruling 3 is
about. Defect shape 3, at the one block where the draft says the conflict is
flagged rather than resolved.

## B6 — sev 2. NEU-503: "The two documents" re-denotes a different pair

draft:l.379 (paragraph 1)
> "Which trial that abstract reports is established by two documents."
— the pair being the casimersen review `@fdacasimersenreview2021` and the registry entry `@nct02500381essence`.

draft:l.394 (paragraph 2, immediately after)
> "The two documents give that study different primary endpoints."
— the pair here being the review and the **topline abstract** `@essence2026topline`.

The definite article points back to the pair just established, and the registry
entry says nothing about endpoints. Both paragraphs are otherwise claim-exact.
Third instance of a referent correct inside its block and wrong once the blocks
are read in sequence.

## B7 — sev 2. NEU-283: the claim's definitional hedge is dropped where the host rule requires it

draft:ll.780–781
> "All were negative on exome sequencing, a gene panel or both, and 9 of the 25 were resolved, which is 36 per cent [@gonorazky2019boundaries]."

claim says:
> "…resolved 36 per cent of them, 9 of 25 — **genetic resolution being the only definition these authors give on the line read** — with causative mutations in coding exons…"

The host subsection opens with its own rule: "No reported yield is comparable to
another unless the prior testing, the endpoint and the denominator travel with
it." Prior testing and denominator travel; the endpoint does not. The chapter
defines the endpoint for the other two muscle cohorts ("A diagnosis there meant a
validated candidate splice-disrupting variant, or a splice-altering variant found
in an exon or deep in an intron" for the 50-patient cohort; the variant classes
for the 70-patient one). So the third cohort arrives with the weakest endpoint and
the strongest-looking rate, under a replacement sentence that explicitly invites
the three to be compared. The block comment calls the hedge "record-internal
language"; it is in the **claim**, is a statement about the source, and is what
the host rule asks for.

## B8 — sev 2. NEU-239: a comparative judgement behind a citation, and an ambiguous "above"

draft:ll.509–510
> "Ascertainment is one thing that separates that 3.8 per cent from the 10 per cent above [@soemedi2017mapsy]."

(a) **The citation.** I opened all six records on that bibkey — NEU-026, NEU-027,
NEU-254, NEU-255, NEU-256, NEU-257 — and none carries a comparison with a
population reporter assay or an ascertainment explanation. NEU-026's claim is the
10 per cent and its only comparator is internal: "against 3 per cent of the common
SNPs tested the same way". What does carry the comparison is NEU-239's **note**:
"This is the denominator that makes the existing NEU-026 interpretable, and the
two must be read together rather than as rival estimates". Under the 2026-12-12
ruling the test "is whether the sentence attributes the reading to a source or to
this book", and this one attributes it to a source. Worth knowing for whoever
repairs it: ascertainment as an explanation *is* claim-licensed in this chapter,
but on the other bibkey and about a different comparison — NEU-030, "attributing
the spread to how each set's variants were ascertained".

(b) **The referent.** The `GOES:` lands the block "immediately AFTER the sentence
'The SpliceAI authors estimated that cryptic splicing causes 9 to 11 per cent of
the pathogenic mutations carried by patients with rare genetic disorders'". So
"the 10 per cent above" is separated from its intended referent — the chapter's
"about 10 per cent, 513 variants" of 4,964 HGMD alleles — by a second figure a
reader will round to the same number. Only the bibkey disambiguates.

## B9 — sev 2. NEU-265: the criterion sentence does not reach the figure that lands next to it

See ruling 8 for the three criteria. draft:ll.679–681
> "The criterion there is expression above 1 RPKM, where the model's criterion was junction coverage, so the two sets answer different questions."

It names two of three criteria, and the unnamed third (`@lord2026bloodrnaseq`, "a
median of 5 transcripts per million", 3,849 genes) is in the paragraph the `GOES:`
deliberately lands the block before. The adjacent pair a reader will compare is 53
per cent (blood) against 32 per cent (congenital myopathy panel), and neither the
block nor the chapter says what separates them.

## B10 — sev 2. NEU-414: six new citations of a preprint-read source, with no version statement

draft:ll.92–100 carries six `[@seddighi2024crypticpeptides]` marks. The record
carries `preprint: true` and its note says "The lines read are the January 2023
bioRxiv preprint in PubMed Central while the recorded DOI is the 2024 journal
version". The draft's contradiction 13 says "The blocks above name the version
status of every preprint they introduce", and it does for the other five preprint
sources it cites (`@lord2023cagi6` "those figures are a preprint's",
`@nykamp2020polyt` "reported in a preprint", `@scheller2023jaccard` "a preprint
puts a price on it", `@svobodova2026nf1pseudoexon` "these figures are a
preprint's", `@yepez2026solverd` "in a preprint"). This block is the exception,
and its comment says so: "The record carries `preprint: true` and the chapter does
not say so at its existing citations, which is in the contradictions below rather
than fixed here." Deferring a repair to the chapter's one existing citation is
reasonable; adding six more undisclosed ones is a different decision, and the
claim that the draft's practice "makes the existing silence more visible" is not
true of this block.

A matching omission, weaker because the chapter discloses abstract reliance in its
callout: of the seven abstract-only sources the draft cites, three say so in prose
(`@aso84brain2024excitability` "The paper is held here as an abstract",
`@cherish2018nusinersen` "That publication is held here as an abstract",
`@essence2026topline` carried throughout as "that abstract" and "The topline
abstract"). The other **four** — `@firefish2021part1`,
`@multiplexedexonrecognition2019`, `@rainbowfish2025presymptomatic`,
`@smn22002copynumber` — do not, and the callout that covers them is the one **B2**
falsifies.

## B11 — sev 2. The delta-0.50 sensitivity collision is unlogged

See ruling 14.

## B12 — sev 2. Contradiction callout 10 describes a clause the prose does not contain

draft:ll.935–940, the callout
> "The block attaches the escalation clause so the two do not silently merge, and nothing above equates them."

draft:ll.271–276, the block
> "Their final dose at month 12 was 0.08 milligrams per kilogram per day [@firefish2021part1]. It was 1.9 times baseline in 17 infants whose final dose at month 12 was 0.2 milligrams per kilogram per day [@firefish2021part1]."

No escalation clause is attached, and the block comment says why: "'after
escalation' is in the note only, so a first draft's sentence saying so has been
cut". The note file's section 3 item 10 has the correct account. So the draft's
foot callout and its own block comment contradict each other on the one point a
lander reading only the draft would act on. The callout also states the escalation
as fact ("the other a dose reached after escalation"), which is the note-only
wording the block was corrected to remove.

## B13 — sev 2. "The chapter cites `@seddighi2024crypticpeptides` three times" — it cites it once

draft:l.954 (callout) and the note's contradiction 13. The chapter has exactly one
`[@seddighi2024crypticpeptides]`, at line 282; three sentences in that paragraph
rest on it. The repair that is "owed" is one citation plus a callout count, not
three citations, and a pass dispatched on the draft's figure will go looking for
two citations that do not exist.

## B14 — sev 3. NEU-353: the prose presupposes what promotion request 13 says it withholds

draft:ll.427–428
> "ASO-84 is a surrogate, so none of that is a result for the compound given to patients."

promotion request 13:
> "**The clinical candidate's names, STK-001 and ASO-22** (NEU-353), and its identity as the compound given to patients. The block writes ASO-84 and the claim's own word 'surrogate'."

The claim's phrase is "A surrogate of **the clinical oligonucleotide**", which
licenses the existence of a clinical compound; the note's phrase is "the drug
given to patients", which is what the prose uses. The sentence obeys the note's
rule and is defensible from the claim, but it is not accurately described by the
draft's own promotion request, and a later pass reading that request will think
the identity is absent from the prose when the sentence turns on it.

## B15 — sev 3. NEU-353: a second rule-shaped sentence

draft:ll.428–429
> "The paper is held here as an abstract, so no current density, firing rate or group size can be given for any of it."

note says: "Abstract-only in the corpus, so no current densities, firing rates or
group sizes may be stated." The first clause is a legitimate statement about this
book's corpus; the second tells the reader what the book may not say, which is the
rule rather than the obedience.

## B16 — sev 3. NEU-413: the scope sentence reproduces the note's rule

draft:ll.75–76
> "It is not a constant to be applied to other regions, other diseases or other stages of either."

note says: "it is that cohort's sorting yield and not a dilution constant to apply
to other regions, other diseases or other stages." The preceding sentence ("That
is a sorting yield from one cortical region of one disease group") is the
claim-supported scope statement and does the work. Lowest confidence of the four
rule-shaped findings, because stating the scope of a figure the sentence before it
cited is explicitly allowed by the draft's header and by `AGENT-BRIEFS.md`.

## B17 — sev 3. NEU-201: an opener out of step with the draft's own practice, and a mechanism the claim states more weakly

draft:l.352
> "One investigation of that neuropathy's cause was done in cells."

Not falsified — on the reading I apply in ruling 2, "One X did Y" introduces an
instance. But every sibling opener in this draft is scoped: "One contest **in this
chapter's records** was run blind", "A second study **in this chapter's records**
bounds the same question", "Two of the presymptomatic trials **in this chapter's
records**". This one is not, and the draft note's own justification for it is the
scoped form ("the only record in the file that addresses the cause"). The
inconsistency is the finding.

draft:ll.359–360
> "The route they propose for it runs through p53 and nucleolar stress in a stem-cell model [@krach2025neuropathy]."

claim says: "branaplam activated p53, produced nucleolar stress, raised expression
of the p53 target BBC3 and disrupted neurite integrity with elevated
neurofilament light chain, **which those authors read as a small therapeutic
window between lowering huntingtin and an off-target neuropathy**".
note says: "The causal chain from p53 to neuropathy is these authors' proposal
built on a stem-cell model, so the chapter should attribute it."

The claim gives findings plus a therapeutic-window reading; the explicit proposal
of a route *to the neuropathy* is the note's. The sentence attributes it, which is
what the note asks, so the defect is narrow: the note's framing arriving behind a
citation. Reported as uncertain.

## B18 — sev 3. NEU-194: "enrolled" where the claim says "treated"

draft:ll.308–309: "So that figure rests on five infants rather than on the 26
enrolled". Claim: "RAINBOWFISH **treated** 26 infants aged from birth to 42 days".
Enrolment and treatment are not the same denominator, and this draft's subject is
denominators.

## B19 — sev 3. NEU-511: the approval date is printed twice, two sentences apart

draft:ll.210–211: "The letter is dated 23 December 2016 [@fdaspinrazaapproval2016]."
chapter, in the paragraph the block is appended to: "Nusinersen was approved as
Spinraza on 23 December 2016 and risdiplam as Evrysdi on 7 August 2020, each with
a priority review and an orphan designation [@fdaapprovalsdataset2024]."
Same date from two sources, two sentences apart — the shape of the 340-junctions
repetition the draft does log. The `GOES:` also says the block "sits directly after
the chapter's 'An FDA dataset … marks neither drug as an accelerated approval'",
and the approval-date sentence intervenes.

## B20 — sev 3. NEU-269's block comment describes a sentence that is not there

comment: "Last sentence OWN VOICE: all four cohort figures above sit on one
bibkey, which is a statement about this book's own records."
actual last sentence: "So the two figures share no denominator."
The sentence the comment describes is in the **NEU-267** paragraph ("The muscle,
myotube and fibroblast percentages in these three paragraphs all come from one
study rather than from several"). The OWN VOICE tag itself is correct; the prose
description is mis-filed, and the lander works from these comments.

## B21 — sev 3. Self-counts that do not reproduce

- "distinct bibkeys cited in the new prose | **35**". I count **34** distinct keys in 169 citation marks across the prose, comments and callouts stripped.
- Merged chapter mean: the draft file says "about 17.7", the note file says "about 17.6". From the stated inputs (786 × 18.4 + 254 × 15.9) / 1040 = **17.79**. Both are low and the two files disagree with each other.

## B22 — sev 3. NEU-266: a comparison the claim makes and the block then unmakes

draft:ll.689–694: "The disease panel widens the gap: of the 132 panel genes, 87 per
cent cleared 1 RPKM in transdifferentiated myotubes … Of the panel genes expressed
in muscle, only 61 per cent were also expressed in fibroblasts … Those last two
percentages are taken over different denominators, and they are not two readings
of one quantity."

Both halves are the claim's ("but the gap widens on the disease panel: 87 per cent
of the 132 neuromuscular panel genes … while of the panel genes expressed in
muscle only 61 per cent"), so the tension is inherited rather than introduced.
Flagged for the record, not as a defect in the writing.

## B23 — sev 3. NEU-413's claim and its own note disagree: samples or cases

claim: "Sorting nuclei from ten ALS-FTD motor cortex **samples** with confirmed
TDP-43 pathology…"
note: "The figure is a gating threshold on TDP-43 immunosignal in NeuN-positive
nuclei from one cortical region of ten ALS-FTD **cases**."

A record-side defect, not a prose one; the draft writes "samples" and is right to.
It matters here because the draft's correction 3 blames the triage for the word:
**C3**.

## Three referents I checked and did not find defective

Recorded because an absence of a finding is only informative if the check is
named.

- **NEU-228, "Whether that gradient shows up in patients has been asked on a named cohort" and "the retention percentages belong to the nasal brushings above."** Both referents are correct at the landing site. The chapter's preceding paragraph is "Modifier alleles turn the fraction into a gradient. In nasal brushings from 13 subjects … the proportion of CFTR mRNA retaining exon 10 fell stepwise with tract composition [@sterrantino2021cftrtgtn]", and the block is appended after it. The closing sentence is the positive form of NEU-228's note ("The isoform ratio is not measured in this paper at all, only inferred from the tract length"), which is the shape of **B3**, but here both halves are in claims the chapter already carries — the tract length is NEU-228's own splicing variable and the retention percentages are the brushings' — so the book's voice is entitled to it. No finding.
- **NEU-014, "A targeted panel reaches a different kind of case."** The comparative is supported by the claim ("molecular diagnoses in two patients who had **no candidate gene at all**") against the chapter's own description of the cohort above it ("26 were undiagnosed with a candidate variant"), rather than by the `figure_idea`'s coverage-versus-cost comparison, which the block correctly does not write. No finding.
- **NEU-363, "What condition those patients were in before dosing" and "Of the 81 patients."** Both resolve correctly: the block lands after "Across the programme two patients died of sudden unexpected death in epilepsy and one of malnutrition", and the chapter's same subsection opens "MONARCH (NCT04442295) and ADMIRAL (ISRCTN99651026) together enrolled 81 patients aged 2 to 18 years". The definite "the 81" has an antecedent and the two 81s are the same 81. No finding.

## What I checked and found clean

- **Every digit.** All numbers in the prose were checked against the cited record's `claim`. No digit in the prose is absent from or altered against its claim. The four factual errors the writer reports fixing in pass one are all genuinely fixed: the third muscle cohort reads "close to the higher of those two" (36 against 35 and 14.3); the CAGI "two of them by a single method" is attached to the 14 mispredicted variants, which NEU-313's claim confirms; the cystic fibrosis table's 39 patients, sweat chloride and FEV1 decline are all assigned to the 5T-plus-class-I-or-II-in-trans subgroup, as NEU-228's claim does; and no "reported since that review" sentence remains.
- **`check_withdrawn.py`: 0 failures** against 19 withdrawn wordings. Five records in this set carry withdrawal notes (NEU-034's three-of-four categories summing to 25, NEU-186's "constant daily dose", NEU-214's untimed dystrophin figure, NEU-230's p-value-free contrast, NEU-269's "measured against each other") and the draft restates none of them. This is the class `AGENT-BRIEFS.md` says cost chapters 1 and 4 thirteen sites each.
- **`check_overlap.py`: no 8-word overlap** against 3,483 stored quotes (the draft says 3,455; the corpus grew under parallel agents, as its note predicts).
- **The absence sentences.** All four hold. 1: LEAD 23 in the `leads:` block — the draft's "LEAD 22" under the repository's zero-based convention — says "No source was found that states what fraction of neurons of a given cortical or spinal cell type has lost nuclear TDP-43 … the searches run for this pass returned cell-type atlases and aggregate-morphology studies rather than a quantified clearance rate", and position 88 narrows it exactly as the draft describes. 2: NEU-267's claim does not carry the matched-patient count and the sentence is scoped to this book's records. 3: verified independently in ruling 12. 4: verified in C8.
- **The arithmetic reasoning.** NEU-309's lower-threshold direction holds under either assignment of 75 and 66.7 per cent (sensitivity 50→66.7 with precision 86→75, or sensitivity 50→75 with precision 86→66.7), so writing it as a direction is sound. NEU-186's fold changes do not reproduce as ratios of its own medians (3.05/1.31 = 2.33; 5.66/2.54 = 2.23) and the draft derives nothing from them. Neither 50 nor 66.7 per cent is a whole number of eleven and no "x of 11" is written.

---

# Part C. The draft's claims about itself

**Twenty-two checkable claims: fifteen hold outright, three hold with a
qualification (C2, C3, C20), four fail (C1, C9, C21's two counts).**

**C1 — FAILS as stated. Correction 1 is not a correction; the triage says it
first, in the same words.**

draft note: "The triage bucketed **NEU-504** as the record that closes W3-3. …
The primary move belongs to **NEU-503**."

triage, entry 4, under its own heading *Correction to how this record should be
read*:
> "NEU-504 is the **second** source for that identification, as its own claim says ('the same link again from the registry rather than the regulator'). The first is **NEU-503**, on `@fdacasimersenreview2021` — a bibkey the chapter cites at L656–659 — whose claim is unused. So the primary move needs NEU-503 and this record strengthens it from a non-regulatory document."

The triage also lists NEU-503 in its supporting table as "the regulator's own
identification of study 4045-301 as ESSENCE". The substance is right and the draft
writes both records in the right order; the claim to be correcting the triage is
what fails, and a lander trusting the corrections list will mis-attribute the
finding.

**C2 — HOLDS WITH A QUALIFICATION. Correction 2 (NEU-173 a skip, not a cryptic
exon).** The event is a skip, in the claim's words ("TDP-43 dysfunction causes
skipping of the KCNQ2 exon encoding the potassium channel pore"), and the draft
writes the skip. But the "cryptic-exon target" phrasing is the **record's own**
`topic:` and its claim's own opening clause, not the triage's invention, and the
triage states the event correctly in the same sentence (ruling 5). The draft's own
word "annotated" is in neither claim nor note. The repair belongs in the record.

**C3 — HOLDS WITH A QUALIFICATION. Correction 3 (NEU-413 samples, not cases).**
The claim says samples and the draft writes samples. But the triage's "cases"
appears only in its *Note caveats* line, where it is reporting NEU-413's note,
which itself says "ten ALS-FTD cases"; and the triage states NEU-178's counts
correctly ("the counts are samples, not individuals"). The conflict is inside the
record: **B23**.

**C4 — HOLDS. Correction 4 (NEU-014 framed from its `figure_idea`).** The triage's
entry 31 heads with "what a targeted panel reaches that a whole-transcriptome
assay does not"; NEU-014's `figure_idea` is "A coverage-versus-cost sketch
contrasting whole-transcriptome short reads, whole-transcriptome long reads and a
targeted long-read panel", and its claim carries no comparison and no cohort
denominator. The triage's method section says it dumped `figure_idea` for
NEU-014, so that is where the framing came from.

**C5–C7 — HOLD. The byline warning, all three parts verified.**

- *Seven against six on the KCNQ2 byline.* NEU-173 against NEU-010 (`brown2022unc13a`): six exact string matches (Keuss M. J., Zanovello M., Brown A. L., Aronica E., Shneider N. A., Fratta P.), plus one surname-and-first-initial pair that is not a full match. Surname-plus-first-initial therefore gives seven and full initials six, as claimed. One caution on the worked example: NEU-173 stores **"Lee, J."** and NEU-010 stores **"Lee, J. H."** (alongside Lee W. C., Lee F. C. Y. and Lee E. B., none of which matches on first initial). Whether the draft's "'Lee J.' there is 'Lee J. H.' here" is back to front depends on what "there" and "here" point at, which is ambiguous in that sentence; a reader who takes "here" as the KCNQ2 record has it the wrong way round. Worth one word of repair, not a correction to the count.
- *Zero against two for Solve-RD.* Verified, and the mechanism is as described: NEU-286 stores "Segarra‐Casas, A." and "Estévez‐Arias, B." with U+2010, NEU-285 stores "Segarra-Casas, A." and "Estevez-Arias, B." with ASCII hyphens, so raw-string matching returns zero and normalised matching returns two.
- *NEU-285's note says three, and the third matches no string.* Verified. The note: "the byline also carries Segarra-Casas, Estevez-Arias and Natera-de Benito from NEU-286". NEU-285's `source.authors` stores that author as **"Benito, D. N. d."** while NEU-286 stores "Natera‐de Benito, D.". The draft's "at least two" in the prose is a correct floor, and the reconciliation it asks for is owed.

**C8 — HOLDS. Every byline count in the prose, all seven correct.** Computed from
`source.authors` with Unicode normalised, compared as exact strings and on
surname-plus-initials:

| draft sentence | records compared | exact matches | verdict |
|---|---|---|---|
| "six name strings … with one of the UNC13A papers … and three with the other" | NEU-173 vs NEU-010 / NEU-013 | 6 / 3 | correct |
| "five name strings … including the last author of both" (NEU-353) | NEU-353 vs NEU-349 | 5, last author Isom L. L. in both | correct |
| "Four of the five name strings on its byline" (NEU-280) | NEU-280 vs NEU-277 | 4 of 5 (Lutz K. is the exception) | correct |
| "two names … one of them matching on surname and first initial only" (NEU-283) | NEU-283 vs NEU-261 | 1 exact (Dowling J. J.) + Gonorazky H. D. against Gonorazky H. | correct, and the partial match is disclosed in the sentence |
| "at least two author names" (NEU-285) | NEU-285 vs NEU-286 | 2 (3 with the mangled third) | correct as a floor |
| "share no name string" (NEU-034) | NEU-034 vs NEU-296 | 0 | correct |
| promotion 16: "one name string in each case" | NEU-034 vs NEU-263 / NEU-270 | 1 / 1 (Baralle D.; Baralle F. E. is a different person) | correct |

**C9 — FAILS at one of its two possible destinations.** "This byline shares two
name strings … with the report this section opens on" is correct for
`@ling2015crypticexons` and zero for the paper the `###` destination opens on. See
**B1**.

**C10–C18 — HOLD (nine counts).** 254 sentences ✓ (`check_style.py`: "254
sentences, mean 15.9"). 85 uncited ✓ (my own split agrees exactly). Mean 15.9 ✓.
Longest 32 and shortest 7 ✓. `check_style.py` 0 issues ✓. `check_overlap.py` 0 ✓.
`check_citations.py` 4 findings, **all four inside the callout blocks** ✓ (lines
854, 963, 1036, 1071). Chapter at 786 sentences and mean 18.4 ✓. About 4,032 words
✓ (I count 4,037 by a slightly different strip).

**C19 — HOLDS, and it is the draft's strongest self-claim.** "The OWN VOICE tags
were regenerated mechanically rather than written by hand." I parsed all **36**
block comments and compared each tag against the sentences that follow it: **36 of
36 exact**, both in which sentence numbers carry no citation and in the block's
sentence total. No mismatches.

**C20 — HOLDS WITH A QUALIFICATION. "`GOES:` anchors quoted from the chapter and
re-matched in it, 41 of 41"; my count is 42.** Normalising whitespace and
stripping citation brackets from the chapter, 42 of the 72 distinct quoted strings
in the draft's comments match the chapter **exactly once**; the other 30 are
quotes of records, reviews, `PROMOTIONS.md` or the draft's own replacement
sentences, not chapter anchors. Only two quoted strings match more than once
("iPSC-derived", 4; "accelerated approval", 3) and neither is a landing anchor.
**The new opening callout duplicates no anchor text**, so the anchors survive it.
Every `GOES:` destination exists, in one place, and the two blocks described as
landing inside an existing paragraph ("No formal hypothesis testing had been
planned for Part 1" → "SUNFISH Part 2 was the randomised test") do sit in one
paragraph. The anchor defects are referential, not positional: **B5**, **B6**,
**B1**, **B19**.

**C21 — TWO COUNTS FAIL.** 35 distinct bibkeys (34 actual) and the merged chapter
mean (17.7 in the draft, 17.6 in the note, 17.79 from the stated inputs). See
**B21**.

**C22 — HOLDS. "All 32 are written", the five supporting records, and every lead
citation.** All 32 ids appear in the draft's block comments and all five
supporting ids (NEU-184, NEU-269, NEU-414, NEU-442, NEU-503) do too; NEU-363 is
written at half strength as described. On the leads, the triage states the
convention ("`PROMOTIONS.md` and the record notes number the `leads:` block **from
zero**; … Every `LEAD n` below is the **repository's** number, that is position
*n+1*"), and the draft follows it. Resolved by content: LEAD 22 → position 23 (the
cell-type fraction search), 26 → 27 (the accelerated-approval grep, "absence of
the phrase in one document is not proof"), 40 → 41 ("Cohort sizes and odds ratios
can change between preprint and journal version"), 70 → 71 (the CAGI6 journal
DOI), 75 → 76 (which contains verbatim "exactly the provenance the chapter's
clinical sentences are supposed to carry"), 79 → 80 and 100 → 101 (the two
incompatible fold-change magnitudes and the two abstract-only primaries, which
together are the prohibition the draft obeys), 87 → 88 (the narrowing of the
standing lead by NEU-413), 106 → 107 ("No line explains when or why the primary
endpoint became 4-step ascend velocity"). All nine say what the draft says.
**No defect**; recorded because a lander grepping the `leads:` block by position
will land one short every time.

---

# Part D. Counts for this recheck

| quantity | value |
|---|---:|
| prose sentences read against their records | **254 of 254** |
| records read in full (`claim` + `note`) | **37** |
| records read as claim plus note, long fields truncated in display | 14 |
| records read as claim text only | 6 |
| records opened for `source.authors` only | 10 |
| chapter lines read line by line | about 740 of 1,421; all 1,421 machine-searched for anchors |
| leads resolved by content | 11 of 107 |
| findings at severity 1 | **1** (B2) |
| findings at severity 2 | **12** |
| findings at severity 3 | **10** |
| of the 23, defects in prose / in comments and callouts / in records | 15 / 5 / 3 |
| referents checked and found sound | 3, named in Part B |
| contradictions ruled on | **13 of 13**, plus 2 the draft does not list |
| of the 13: chapter wrong / draft wrong / both stand | 2 / 0 / 11 |
| of the 13: needing a new record before they can be stated | 2 (rulings 4 and 10) |
| of the 13: where the draft asks for a promotion it does not need or needs differently | 2 (rulings 3 and 10) |
| the draft's claims about itself checked | **22** |
| of those: hold / hold with a qualification / fail | 15 / 3 / 4 |
| byline counts recomputed | 7 in the prose plus 1 in a promotion request, all correct; 1 referent wrong (B1) |
| gates re-run on the draft | 5, of which 4 pass and `check_citations` fails only inside the callouts, as the draft says |
| 8-word overlaps between this file and any stored audit quote | **0** |

## One paragraph on whether the draft over- or understates its evidence

It understates, consistently, and that is the right direction. Across 254
sentences I could not find a digit that is not in its claim, a direction reversed
or a tier inflated, and the four defect classes this project keeps rediscovering —
withdrawn claim wording restated, an unscoped absence, a number lifted from a
note, a count of how much evidence exists — are each represented here by one or
two instances where earlier chapters produced a dozen. The failures that remain
are mostly of one kind, and it is the kind the writer itself named: sentences true
inside their block and wrong, or merely ambiguous, at the place the `GOES:`
comment sends them. Four of the twenty-three findings are that (**B1**, **B5**,
**B6**, **B19**), and the first of them puts a byline count beside a paper it
shares no author with unless the reader resolves "this section" upward to the
`##`. The finding that should hold the merge is **B2**, which is not the draft's
fault at all: merging 25 new sources into a chapter whose opening callout counts
its own sources makes the chapter lie about itself, and I have confirmed by
reading the gate that nothing in this repository can see it. On the thirteen, the
draft's reading is sound in eleven places, and the merge needs one chapter
sentence changed — the muscle-cohort count — plus the preprint disclosure the
chapter already owed and the callout recount. Where I would press hardest is on
the promotion requests: the facts that would settle the EMPEROR window and the
FIREFISH 17 are both available without opening a paper — the first from two claims
already in the file, so promotion request 15 should be withdrawn rather than
filed, and the second from the NDA 213535 review that five other records already
read — while the requests as written ask for an absence and for an escalation
clause, neither of which would resolve the conflict it is filed against.
