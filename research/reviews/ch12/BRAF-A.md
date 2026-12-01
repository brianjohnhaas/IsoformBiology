# ch12 BRAF-A: fidelity audit of DRG-127..141 plus amended DRG-080, 119, 123, 126

Date: 2026-12-01. Scope: the fifteen records DRG-127 to DRG-141 in
`research/12-proteoforms-drugs.yml` plus the four amended records DRG-080, DRG-119, DRG-123,
DRG-126 — nineteen records in all. Nothing else was looked at. No file in the project was edited.

Conventions in this report: text inside double quotes is the source's own wording, copied for the
audit only; `>` stands for the `&gt;` the parse stores. Defect tags are **claim** (the claim text),
**lines** (the `evidence.lines` set), **topic**, **note**, **figure_idea**.

Sources. Each was dumped whole with `paperclip cat` and then read where it bore on a record:
- Aya 2024, Cell Reports: `/clipboard/braf/usr_43dc345219f1/content.lines`, L1–L243 (read L30–L134,
  L148–L150 reference list, L165–L241 methods)
- Johnson 2018, Pigment Cell Melanoma Res: `/clipboard/braf/usr_302497547ad7/content.lines`, L1–L76
  (read L20–L76 including Table 1 at L73–L75)
- Rizos 2014, Clin Cancer Res: `/clipboard/braf/usr_da02758a0830/content.lines`, L1–L179 (read
  L13–L17, L26, L35, L56–L116, L121, L132, L139–L142, and Table 1 at L62–L72)
- Shi 2014, Cancer Discovery: `/clipboard/braf/usr_277e2cb81eaa/content.lines`, L1–L156 (read
  L1–L15 bylines and affiliations, L28–L30)
- Poulikakos 2011, Nature: `/papers/PMC3266695/content.lines`, L1–L71 (read L15–L27)
- also, for records that cite them: `/papers/45067721/content.lines` (L1, the 2018 abstract cited by
  DRG-123 and DRG-126) and `/papers/PMC5426037/content.lines` (L1–L64, Pupo 2017, DRG-119's source)

Tooling note for the next pass: `paperclip cat <path>` with no `--lines` returns a whole clipboard
document with its lines intact, which is far cheaper than repeated greps; on a `/papers/` document
the same command returns only a preview and needs `--full`.

Quote check: all nineteen `quote` values were tested as exact substrings of the parsed bodies. Every
one matches byte-for-byte, and in every case the matched line is one the record cites. No quote
defects anywhere in scope. Where a claim rests on a line the record does not cite, that is listed
below as a **lines** defect.

---

## 1. DRG-139 — the three cited sources are misidentified (note)

Record note: "Two of the three cited sources are the papers at DRG-136 and DRG-138; the third is a
2015 paper not held here."

Source: at L113 the figure carries superscripts 17, 18, 23. The reference list (L148) gives ref 17 =
Poulikakos et al. 2011 Nature, ref 18 = Rizos et al. 2014 Clin Cancer Res (= DRG-136), ref 23 =
Johnson, D.B., Menzies, A.M., Zimmer, L., et al. (2015), *Acquired BRAF inhibitor resistance: A
multicenter meta-analysis…*, Eur J Cancer 51, 2792–2799. Shi et al. 2014 (= DRG-138) is ref 27 in
this paper and is not among the three.

Fact delta: the three are the 2011 paper, Rizos 2014 (DRG-136) and the 2015 multicentre
meta-analysis; DRG-138 is not one of them. Consequence for the note's range sentence: six of
forty-eight is not a member of the range *as cited here*, because Shi 2014 is not one of the three.
Both of the cited primary series report about 32% (2011: six of nineteen = 31.6%; Rizos: twelve of
thirty-eight = 31.6%), so neither can be singled out as supplying the top of the range; the third
source, which is a meta-analysis, is not held and cannot be checked.

Two further facts about the same sentence:
- "exactly three" is true of L113 only. The same "up to 30%" appears at L35 carrying refs 8,16–25
  (eleven references) and at L31 (the summary) carrying none.
- the source restricts the population: "up to 30% of patients receiving BRAF inhibitor monotherapy"
  (L31, L35); L113 has "melanoma patients under BRAFi". The claim's "treated patients" drops the
  monotherapy restriction.

The claim's core point — that the figure is cited in the 2024 paper and not measured in it — is
correct, and the note's own numbers for the three published series are right (2011 L15/L25; Rizos
L75; Shi L30, 13%).

## 2. DRG-133 — four problems around the 2,835 / eight / two chain

The chain itself is right: 2,835 metastatic samples screened, eight expressing an altBRAF, deletion
evidence in two of the eight (L96, L97).

(a) **lines.** The record cites L97 only. L97 carries "Of the 8 tumor samples … was detected in 2
cases"; the 2,835 and the eight are at L96. Fact delta: `lines: L96,L97`.

(b) **claim — the population is pan-cancer.** L96: the 2,835 metastatic samples come "from a variety
of cancer types", the eight altBRAF-positive tumours are named as melanoma, NSCLC, breast, kidney and
prostate, and only three were BRAF V600E ("2 melanomas and 1 breast carcinoma"). The per-type tally
(melanoma 2, NSCLC 2, breast 2, kidney 1, prostate 1) is from the Figure 4A table OCR at L107, which
agrees with L96's list. The two deletion cases are one melanoma and one ER+/HER2− breast carcinoma
(L97, L121). Fact delta: the screen was pan-cancer; two of the eight were melanomas; one of the two
deletion cases is a breast carcinoma. Without that, the record reads in a melanoma chapter as eight
melanomas.

(c) **claim — the patient result is read-level evidence, not a confirmed deletion.** L97: "evidence
for intragenic deletions—supported by the detection of multiple reads aligning simultaneously to
distant genomic regions of BRAF—was detected in 2 cases, compatible with the production of …", and
the two figure legends say "potentially explaining" (L120, L121). No PCR or Sanger confirmation was
done in these tumours, unlike the cell lines (L91, L103). Fact delta: in patients the finding is
read-alignment evidence compatible with a deletion; the breakpoint was not independently confirmed.

(d) **claim — "sequenced most deeply across the gene".** L97 says "particularly high WGS coverage in
this genomic region, compared to the rest of the samples", offered as "a rationale for why the
deletions were only readily detectable in these samples". Fact delta: the comparison is coverage in
that region, not across the gene, and it is relative ("particularly high … compared to the rest"),
not a ranking. The per-sample coverage figures in Figure 4A are track-scale maxima recovered from a
run of OCR'd digits (L107) and should not be put into a record; they do indicate the margin at the
lower of the two is thin, which is a reason to keep the claim relative rather than superlative.

## 3. DRG-136 — all four numbers verified; the patient count is recoverable, and the topic is wrong

Verified in Rizos 2014: twelve of thirty-eight progressing tumours (L74, L75); fifty-nine tumours =
38 progressing + 21 matched pre-treatment (L26, L56); thirty patients (L26, L56); dabrafenib in 22 of
30 and vemurafenib in the rest (L56). No byline overlap with Poulikakos 2011. All four of the
record's figures are right, and the quote is exact on L75.

(a) **topic.** "an independent patient frequency" labels a per-tumour measurement as a patient
frequency — the units trap the note itself warns about. Fact delta: the frequency is per progressing
tumour.

(b) **note — the 31% is unexplained, and the note's "does not reconcile" is literally correct.** Two
readings are available and neither is the paper's own:
  - the discussion reports other mechanisms as percentages "of patients" using the per-tumour
    numerators — "BRAF copy-number gains in 8% of patients" (L142) and N-RAS "8%" (L141) are the
    three-of-thirty-eight results of L74 — which suggests the 31% is the tumour figure relabelled.
    Against this, twelve of thirty-eight is 31.6%, which the results print as 32% (L74, L75), not 31.
  - nine of twenty-nine is 31.0%, and nine is the patient count in (c) below; the denominator 29
    appears only as the number of progressing tumours with transcriptome data (L71, L88).
Fact delta: record both readings as readings; the paper never states what its 31% is a fraction of.

(c) **patient-level count: recoverable, and it is nine of thirty.** Table 1 is in the parse (L62–L71)
and lists the resistance mechanism of every progressing tumour per patient. The patients with a BRAF
exon-deletion transcript are 4 (exon 2-10Δ), 7 (4-8Δ), 9 (2-10Δ), 10 (Prog 2, 4-8Δ), 15 (2-10Δ with
N-RASQ61K), 22 (2-10Δ and 2-8Δ in one Prog), 23 (2-8Δ), 27 (2-8Δ) from L63, and 28 (four Progs:
2-8Δ, 4-8Δ, 2-8Δ, 4-8Δ) from L70 — nine patients, twelve progressing tumours, which reproduces both
the twelve-of-thirty-eight count and the per-span breakdown at L75 (three with 2-10, four with 2-8,
four with 4-8, one tumour with two transcripts). Fact delta: nine of thirty patients (30%) and twelve
of thirty-eight progressing tumours (32%) are both available and consistent; the "31%" matches
neither exactly. Carry the caution that L75's "matched pretreatment samples from 9 of these 12
patients" calls the twelve tumours patients, which conflicts with Table 1 and with L113 ("Patient 28
had four Prog tumors expressing various BRAF splice variants"); that sentence's own "9" is about
matched-sample availability and should not be confused with the nine patients counted here.

(d) **caution, not a defect.** A third value exists: the Figure 1A pie OCR (L82) reads "BRAF splice
variant 29%", and its other slices (N-RAS 5%, MEK1 5%) disagree with the text (8%, 3%). Figure OCR in
these parses is unreliable; use L74, L75 and Table 1 only.

(e) **note — a hedge that can be settled.** "the same Sydney group as the patient sequencing at
DRG-119, whose three patients may well be drawn from it": Pupo 2017 selects "Patients 7, 10 and 28
[5]" (PMC5426037 L19) and its ref [5] is Rizos 2014 (PMC5426037 L57). Rizos Table 1 lists patients 7,
10 and 28 as splice-variant cases (L63, L70), and L116 names patient 10's splice variant in running
text. Fact delta: DRG-119's three patients are drawn from the DRG-136 cohort; the two records share
patients, not merely an institution.

## 4. DRG-130 — "each carrying a different one of the shortened messages" is inflated (claim)

Five lines is right (L114: "4 different classical examples of melanoma cell lines in which acquired
resistance to vemurafenib was previously documented … and for an additional one generated in the
course of this project"), and the deletion-matches-the-missing-exons point is right (L114 quote;
L93 "cell line-specific genomic deletions").

The transcripts are four, not five. Across C3, the two 1205Lu sublines, M397AR and SK94AR the
isoforms are BRAF3-9, BRAF1-9, BRAF2-11, BRAF1-11 and BRAF1-9 again (L62, L63, L92): BRAF1-9 occurs
in two of the five lines. Fact delta: five lines, five line-specific deletions, four distinct
transcripts.

Two traps for the correction pass:
- the paper contradicts itself on which 1205Lu subline carries which isoform. L63: "the resistant
  PRT#3 and PRT#4 sublines (derived from 1205Lu) expressed BRAF1-9 and BRAF2-11, respectively";
  L92 and the Figure 3 panel OCR (L83) have PRT#4 = BRAF1-9 and PRT#3 = BRAF2-11. Do not attribute an
  isoform to a named 1205Lu subline.
- whether the two BRAF1-9 lines carry *different* breakpoints is not stated in the text. L93 says the
  deletions are cell line-specific and L102 describes "the assortment of BRAF intragenic deletions
  and their corresponding breakpoint coordinates … for the indicated resistant melanoma cell lines",
  but the coordinates themselves are only in Figure 3B, whose OCR (L83) is garbled. Do not assert
  distinct breakpoints for those two lines from this parse.

## 5. DRG-080 — claim exceeds its cited line, and the five-genome count is unsupported

(a) **claim.** Whole-genome sequencing is named for parental SKMEL-293 and resistant C3 (L65) and for
PRT#4 and SK94AR (L92: "Following similar approaches (including WGS of PRT#4 and SK94AR; Figure
S4)"). For PRT#3 and M397AR the paper says breakpoints were identified by those approaches and shows
PCR/Sanger confirmation (L92, L103). L114 is loose enough to be read either way ("we detect BRAF
deletions by WGS, as well as by PCR amplification followed by Sanger sequencing, for 4 … and for an
additional one"). Fact delta: only three of the five resistant lines are *named* as whole-genome
sequenced; breakpoints were mapped and PCR/Sanger-confirmed in all five. "Sequenced the genomes of
five resistant melanoma lines" is not supported by any line of this paper.

(b) **lines.** The record cites L31 (the summary) alone, and L31 carries none of the claim's counts —
not the five lines, not the two tumours, not the exon-matching. Fact delta: add L92 and/or L114 for
the cell lines and L97 for the two tumours.

(c) **claim.** "matching deletions in two patient tumours": one melanoma, one ER+/HER2− breast
carcinoma (L97), and defect 2(c) applies to "found … deletions" here too.

(d) **topic.** "counter-evidence: the BRAF variants may be genomic after all" is the abstract-only
topic and now understates a claim that says the splicing account "was overturned".

## 6. DRG-135 — the authors do not say the drug only selects (claim, note)

Claim: "The authors take this to mean that deletions in this stretch of the gene arise on their own,
with the drug selecting the cells that carry them rather than causing them."

L116 supports the first half: treatment-naive detection "suggests that genomic alterations in the
region of the BRAF genomic locus spanning introns 1 and 11 are relatively frequent, even in the
absence of selection pressure". The second half is contradicted in the same discussion. L117: "It
will be of interest to investigate whether MAPKi contribute to the generation of altBRAFs … It is
conceivable that MAPKi might promote genome rearrangements like those described in this report, which
would then be followed by clonal selection." L127 lists as unresolved whether the region is
intrinsically unstable "or whether such heterogeneity emerges frequently and widely in cancer
samples; and BRAF deletions become apparent because of their selective advantage".

Fact delta: the authors hold that the lesions occur without drug exposure, and leave drug-promoted
rearrangement open as untested. Remove the exclusive contrast from the claim ("rather than causing
them") and from the note ("on this evidence it does not even create the lesion"). This is the
inference-stated-as-measurement defect the audit was asked to hunt for, and it is the clearest one in
the set.

**lines**: L116 carries only the treatment-naive half; the "tumours lacking the target mutation" half
is at L60 (BRAF K601E and BRAF wild-type melanomas) and L117. Add one of those.

## 7. DRG-137 — the heterozygous full-length result belongs to the pre-treatment biopsies, and is hedged

Claim: "… while full-length message from the same tumours carried both the mutant and the normal
form."

L75: "A single full-length BRAF RT-PCR product was present in matched pretreatment samples from 9 of
these 12 patients. Full-length BRAF was usually heterozygous for wild-type and mutant transcripts,
indicating correct BRAF splicing from both alleles in the pretreatment sample."

Two fact deltas: the sample set is the matched pre-treatment biopsies, not the progressing tumours
that carry the short transcripts; and the result is hedged "usually", not universal. If the
availability figure is used, quote it as the paper words it ("9 of these 12 patients") and flag it,
because that sentence's units are the ones defect 3(c) shows to be unreliable.

Quote caution, not a mismatch: the stored line reads "always homozygous for BRAFV600", which read
literally says the opposite of the claim. The parse carries "BRAFV600E" elsewhere in the same
document, and this cohort is one-third non-V600E (L72: twenty V600E, nine V600K, one V600R), so
either a lost superscript or deliberately generic wording is plausible. Check the printed PDF before
quoting this fragment. The mutant reading is independently corroborated by Pupo 2017 (PMC5426037
L33: "the shorter, variant BRAF transcripts are derived only from the mutant BRAF allele [4, 5]").

**note**: the note says the allele restriction "was on record in patients ten years earlier, read off
RNA alone", counting back from 2024. True, but the earliest patient-level statement is 2011, not
2014 — PMC3266695 L27: "the alternative splicing forms identified in the cell lines and patients were
in frame and confined to the mutant BRAF allele." If the note's point is priority, it belongs to the
paper being overturned.

## 8. DRG-129 — the note attributes the wrong explanation to the 2024 authors (note)

Note: "An array of that era compares copy number in windows far wider than the deletion, so a
single-copy loss of a few tens of kilobases in part of a population is near its detection floor. That
reading of why it was missed is the 2024 authors' explanation, recorded at DRG-133's note."

The 2024 authors' stated explanation is cell heterogeneity. L91: "we considered the possibility that
cell heterogeneity may have hidden the presence of genomic deletions present in only a sub-population
of cells." The note's "in part of a population" matches that; the array window-width and
detection-floor argument does not appear anywhere in the paper (CGH occurs only at L36, L91, L115).
The cross-reference is also wrong: DRG-133's note records a different rationale, insufficient
sequencing depth in patient tumours.

Fact delta: the heterogeneity/subpopulation explanation is the authors', at L91; the array-resolution
argument is the record's own reasoning with no source; the cross-reference should point at L91, not
at DRG-133's note. The claim and quote of DRG-129 are sound.

## 9. DRG-132 — two overstatements (claim)

(a) "In every resistant line examined, the shortened message came only from the mutant copy of the
gene and never from the normal copy." One of the five lines has no normal copy: L64, "As expected,
full-length BRAF of SK94AR clone AR2 was associated with T1799A, in line with the homozygotic status
of T1799A in SKMEL-94." Fact delta: the allele comparison is uninformative in that line; the paper's
statement is that the altBRAFs were produced from the T1799A allele, not that a normal copy was
tested and excluded everywhere.

(b) The paper's inference is hedged: trans-acting changes "would be unlikely to discriminate between
alleles" (L64). Fact delta: "unlikely to", not the record's "would have no way to".

## 10. DRG-131 — both halves hold; the cited lines are wrong (lines)

Both halves verified. The substitution is in the resistant line's genome: "the resistant cell line
contains a C>T change located in intron 5 and a C>G change located at position −51 from the 3' splice
site of intron 8" (sentence runs L65→L76), and it is the position the earlier minigene work used
("Previous work reported that C>G at this position induced splicing between exons 3 and 9 in a
minigene system", L76). The failed replication is the quote, on L76. "Several cell lines" is
supported by "a variety of cell lines"; the paper never enumerates them (the methods name only 293T
and "melanoma cells", L240), so no number can be attached to that half.

Defect: `lines: L75,L76`, anchored on L75. L75 is the Figure 2E legend (CRISPR RT-PCR of
BRAF T1799/del1801_1806) and supports nothing in this claim. Fact delta: `lines: L65,L76`, anchor
L76.

**note** check: "the 2024 authors thank the originators for the reporter" is right — L134, "We thank
Tom Misteli and Maayan Salton for sharing their minigene reporter", and the key resources table lists
"WT and −51 BRAF mutant fluorescence reporter … Salton et al.30" (L181). The inference drawn from it,
"so they tested the same construct among others", is not stated; the five designs are in Figure S3A
(L236).

## 11. DRG-140 — "single" is not in the source (claim)

L31: "The breakpoints resulted in an internal, in-frame deletion rather than a fusion product, which
was confirmed by RNA sequencing." Fact delta: the RNA result distinguishes an in-frame internal
deletion from a fusion product; it says nothing about how many transcripts were seen, so "a single
shortened message" is unsupported, and "fusion with another gene" is the record's gloss on "fusion
product". The DNA half is right: breakpoints in introns 1 and 8, loss of exons 2–8 (L31).

## 12. DRG-134 — "cannot" for "difficult" (claim)

L127: "thus making it difficult to provide accurate estimates of the prevalence of alternatively
spliced isoforms and of the universal presence of genomic deletions associated with them." Fact
delta: the authors report the two estimates as difficult, not impossible; the record's "cannot say"
and "nor show" harden the limitation into an admission. Everything else in the record is accurate,
including the two reasons (tumour heterogeneity, insufficient coverage).

## 13. DRG-141 and DRG-123 — the 0.4 per cent denominator is right; three note items

The denominator checks out and both notes state correctly what it is a fraction of. L32: "Among 2439
melanomas, 10 additional BRAF internal deletions were identified (0.4% of all melanomas)." 10/2439 =
0.41%, and the paper's own parenthesis says "of all melanomas", i.e. all melanomas in the Foundation
Medicine series, not resistant melanomas. DRG-141's claim and DRG-123's "ten further internal
deletions, 0.4 per cent …, nine of them alongside a BRAF mutation" are both supported, and Table 1
(L74) corroborates independently: ten melanoma rows, nine with a concurrent BRAF mutation — six V600
(V600 K601>E, V600E, V600K, V600E, V600E, V600E) and three atypical (T599I, L597S, D594G) — beside
sixteen non-melanoma rows.

(a) **note, DRG-141.** "Most of those 2,439 were presumably never treated with a BRAF inhibitor" has
to stay a presumption and cannot be sourced to this paper: Table 1 reports disease ontology and
RAS/BRAF mutation status only, and no treatment status is given for the cohort or for the ten.

(b) **note, DRG-123.** It contains "the roughly 30 per cent of resistant patients reported to express
the shortened transcripts" — the phrasing DRG-139's note forbids, and the source figure is "up to
30%". Fix for internal consistency.

(c) **fact worth adding.** The ten melanoma deletions are not ten copies of the index lesion: Table 1
(L74) lists spans 2-8, 4-8, 2-10, 3-10 and 3-8 among them.

## 14. DRG-127 — "was settled" is the record's verdict, not the paper's (claim, figure_idea)

The experimental content of the claim is exact against L91: WGS of the parental line and its resistant
derivative, a coverage drop in two introns in the resistant line, reads spanning both introns, and a
genomic-DNA PCR product Sanger-sequenced to the predicted junction. The note's grounds for treating
SKMEL-293 as SKMEL-239 also check out — the paper credits "David B. Solit and Neal Rosen for the
SKMEL-293/C3 cell lines" (L134, L167) and cites ref 17 for the models.

(a) **claim.** "The question of what produces the shortened BRAF messages was settled by …" is a
verdict the source does not state; the paper's own words are "changes the prevailing paradigm" (L93)
and "challenge the classical view" (L115). It is also scoped beyond the cited line: L91 covers one
resistant line, and the five-line result that makes the case general is at L92 and L114. Fact delta:
either attribute the strength to the paper's wording, or carry L92/L114 in the lines so the claim's
reach matches its evidence.

(b) **figure_idea.** It has resistant-clone depth "falling to nothing" between the breakpoints. L91
reports "a decrease in the sequencing coverage at specific regions", and the deletion is present in a
subpopulation, so a track drawn to zero would overstate the data.

## 15. DRG-119 — claim sound; two note items

Claim, quote and line are correct (PMC5426037 L19), the three patients are a subset of five the
authors say they know of (L18), and the byline independence holds.

(a) **note.** "Absent in these patients, present in that clone, and without a reproducible effect in
either" — the replication failure was in cell lines and minigene reporters (Aya L76), not in
patients, so "in either" has no referent on the patient side.

(b) **note.** "The case is no longer open" is broader than this record carries; the record's own
scope is the branch-point test in three patients.

See also defect 3(e): these three patients can now be tied to the Rizos cohort.

## 16. DRG-138 — record sound; one ambiguous phrase in the note (note)

Six of forty-eight (13%) is verified at L30, and the denominator restriction is exactly as the record
states: "progressive tumors with available patient-matched baseline tumor RNA". The note's
independence arithmetic is right — eight authors shared with Poulikakos 2011 (Shi, Kong, Moriceau,
Dahlman, Kelley, Sosman, Ribas, Lo) — and so is the shared-institute point: Shi affiliation 11 is
"Melanoma Institute of Australia, Westmead Millennium Institute, Westmead Hospital, University of
Sydney" (L15), matching Rizos affiliations 1 and 4 (Rizos L15), with Kefford and Long on both
bylines.

Defect: "including its first author" can be read as the 2011 paper's first author, who is Poulikakos
and is not on this byline. Fact delta: the shared author who is a first author is Shi, first author
of the 2014 paper and seventh of the 2011 one.

## 17. DRG-123 — claim supported by the abstract; one timing qualifier the full text adds (claim)

The claim follows its cited abstract line exactly, including "progressing on dabrafenib with
trametinib" ("a patient who progressed on dabrafenib and trametinib", `/papers/45067721` L1). The
full text adds a qualifier: trametinib was discontinued at about four months and the progressing
lesion was resected about two months later, while the patient was on dabrafenib plus ipilimumab
(L26; treatment timeline OCR at L63). Fact delta: the sequenced progression sample post-dates
trametinib withdrawal. This does not contradict the abstract, but a chapter sentence that puts the
deletion "under dabrafenib and trametinib" is tighter than the biopsy timing supports.

---

## Checked and sound (one line each)

- **DRG-128** — correct, and correctly marked as the 2024 authors' account of the 2011 reasoning (L36).
- **DRG-129** — claim and quote sound; only the note is defective (defect 8).
- **DRG-126** — correct on the abstract it cites, and corroborated by the full text ("a novel BRAF
  internal deletion mimicking previously reported alternative splicing events", L33); the note's
  315-gene/28-intron panel detail is right (L27).
- **DRG-131** — both halves of the claim sound; only the lines are wrong (defect 10).
- **DRG-136** — all four numbers right; topic, note and patient count are the defects (defect 3).
- **DRG-138** — claim, quote, line and denominator restriction all sound (one note phrase, defect 16).
- **DRG-141** — claim exact against L32; only the note presumption (defect 13a).
- **DRG-119** — claim, quote and line sound (two note items, defect 15).
