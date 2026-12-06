## One approved panel, one splice variant {#sec-approved-splicing}

What an approved device may report about splicing is set out in
@sec-frozen-device, with this panel's splice-variant scope and its calling rule.
What that section does not give is the validation behind the claim, or the
thresholds a junction clears to reach the report.

The validation behind that single approved splice-variant claim is thin.
Concordance for the EGFRvIII splice variant was assessed in 16 formalin-fixed
brain RNA samples [@fdatsocomprehensivessed2024]. The comparator was a validated
quantitative PCR assay [@fdatsocomprehensivessed2024]. Three of the samples were
positive and 13 negative [@fdatsocomprehensivessed2024]. Positive and negative
agreement were both 100 per cent, with confidence intervals beginning at 44 and
77 per cent respectively [@fdatsocomprehensivessed2024]. The positive agreement
figure rests on those three samples.

Inside the same panel the two RNA gates are not one kind of rule. A fusion is
called only at a fusion score of at least 0.45, with at least five deduplicated
supporting reads [@fdatsocomprehensivessed2024]. That score is itself a weighted
sum [@fdatsocomprehensivessed2024]. It folds in how many reads support the call,
the length of the assembled contig, the homology at the breakpoint and further
metrics [@fdatsocomprehensivessed2024]. A splice variant is called only at a
splice score of 1 [@fdatsocomprehensivessed2024]. The labelling's own footnote
builds that score up 0.1 at a time, one step per read supporting the junction, to
a ceiling of 1 [@fdatsocomprehensivessed2024]. So the splice gate is a demand for
ten reads rather than a yes-or-no flag. Failing either gate means the event goes
unreported [@fdatsocomprehensivessed2024].

A second rule works on the sample rather than on the call. If the median
coefficient of variation of coverage across gene bodies exceeds 0.93, no fusion
and no splice variant result is called for that sample
[@fdatsocomprehensivessed2024]. The panel's own clinical bridging study shows how
often a sample never gets that far. Of 208 fusion-positive patients drawn from
three therapeutic trials, 138 (66.3 per cent) were evaluable on the assay
[@fdatsocomprehensivessed2024]. Fifty-four (26.0 per cent) had no sample
available or too little of it [@fdatsocomprehensivessed2024]. Fifteen (7.2 per
cent) failed sequencing, and one was not tested through a protocol deviation
[@fdatsocomprehensivessed2024]. More patients were lost for want of a sample than
by a failure of the sequencing.

One approved route to a splicing biomarker measures no transcript at all. The
companion-diagnostic indication covers single-nucleotide variants and insertions
or deletions that lead to MET exon 14 skipping, called from tumour DNA
[@fdaf1cdxmetex14ssed2020]. The splicing consequence is inferred from the
sequence change. The input the indication names is DNA isolated from
formalin-fixed tumour tissue [@fdaf1cdxmetex14ssed2020]. That device also counts
its own content two ways. Its 324 genes carry substitutions, insertions and
deletions and copy-number alterations, and select gene rearrangements are then
added with no figure attached [@fdaf1cdxmetex14ssed2020]. The device description
instead gives coding exons for 309 genes, a promoter region, a non-coding RNA,
and intronic capture across 34 genes that are rearranged often, 21 of those also
covered through their coding exons [@fdaf1cdxmetex14ssed2020]. The document
totals that as 324 genes [@fdaf1cdxmetex14ssed2020]. So the gene figure in the
indication is not the set in which the device detects rearrangements.

Outside that approval, laboratories do measure the splicing consequence in RNA
and report it. A MET intron-exon boundary mutation yields a transcript joining
exons 13 and 15 [@stockley2023consensus]. Dual DNA-and-RNA panels can see that
event in either analyte [@stockley2023consensus]. Of 17 Canadian clinical
molecular laboratories surveyed, 71 per cent (12 of 17) said they reported the
resulting RNA fusion as well as the DNA variant [@stockley2023consensus]. An RNA
measurement of MET exon 14 skipping has also served as a central enrolment test
in a registration trial. Patients were tested for MET exon 14 skipping by one of two
central methods [@fdatepmetkoreview2021]. The two were circulating tumour DNA
from plasma and RNA from fresh or archival formalin-fixed tumour biopsy tissue
[@fdatepmetkoreview2021]. Testing by both was recommended and was not required
for enrolment [@fdatepmetkoreview2021].

One clinical assay does report a single transcript form as its result, and what
this book's corpus holds of it is two abstracts. A quantitative RT-PCR
measurement of AR-V7 messenger RNA in circulating tumour cells, enriched on a
standard platform, returns an AR-V7-positive or AR-V7-negative score
[@arv7mrna2018indepth]. A 2022 review identifies AR-V7 as an alternatively
spliced form of the androgen receptor [@exosomesprostate2022management]. That
review describes its detection in circulating tumour cells as promising rather
than established [@exosomesprostate2022management]. The analytical figures come
from cell-line dilutions: a coefficient of variation of 9 per cent across 37
measurements, spanning what amounts in RNA to 0.2 through 12 cells of a positive
cell line [@arv7mrna2018indepth]. The detection limit was 0.3 cells and the
quantitation limit 3 cells [@arv7mrna2018indepth]. Results did not differ between
five technicians or two laboratories [@arv7mrna2018indepth]. In a prospective
study of 45 patients with metastatic castration-resistant prostate cancer, 13
were ineligible, 22 scored negative and 10 positive [@arv7mrna2018indepth]. The
median time from sample to informing the physician was 7 days, within a range of
2 to 11 days [@arv7mrna2018indepth]. What reaches the report in both of these
assays is a presence or an absence.

## Transcriptomes in the clinic {#sec-clinical}

The honest summary of adoption comes from a 2025 validation of an integrated
tumour DNA-plus-RNA exome assay. It describes RNA-seq as the standard way to
measure fusions and characterise tissue phenotype, while stating in the same
sentence that its clinical adoption remains limited [@yudina2025clinical].

A micro-costing of an established German clinical workflow put the total per
case, excluding value-added tax, at 5,273.11 euros at 300 cases a year and
3,455.00 euros at 2,000 cases a year [@altburger2026implementing]. That is a
genome and a transcriptome together, and not a transcriptome alone. The 300-case
base case was chosen as roughly what a university medical centre is reimbursed
for annually under the national model project [@altburger2026implementing]. Those
authors leave out a 20 per cent overhead that other studies include, which would
add about 1,055 or 691 euros per case at those two volumes
[@altburger2026implementing]. Within that workflow the transcriptome is the cheap
half. Whole-transcriptome consumables came to 278.86 euros per case, 11.3 per
cent of all consumable costs [@altburger2026implementing]. Sequencing flow cells
were the largest single contributor to the total [@altburger2026implementing].

Turnaround has been measured at two scales, and the two are not one quantity.
Across 517 cases split between two targeted RNA panels, median turnaround was six
to nine working days [@kirchner2019rnabased]. Hands-on library preparation ran to
two to six hours [@kirchner2019rnabased]. Specimens dropped out at 2.4 per cent
(7 of 292) on one panel and 2.1 per cent (5 of 237) on the other
[@kirchner2019rnabased]. A national pilot measured the whole pathway instead of
the assay [@auzanneau2020feasibility]. From reception of the sample to the
molecular tumour board report, combined exome and RNA sequencing took 44 calendar
days [@auzanneau2020feasibility]. Those were metastatic colorectal cancer and
advanced soft-tissue sarcoma samples run across two platforms
[@auzanneau2020feasibility]. The pilot judged 44 days to fit inside the seven
weeks the care pathway allowed [@auzanneau2020feasibility].

RNA integrity is where a measurement became a rule about which patients are
tested. In the same pilot, tumour RNA with an integrity number above 6 sequenced
successfully in every case [@auzanneau2020feasibility]. Library yield fell below
an integrity number of 7 [@auzanneau2020feasibility]. RNA with an integrity
number under 3 could not be sequenced with the stranded messenger RNA protocol in
use [@auzanneau2020feasibility]. The trial that followed decided not to sequence
anything under 5.5 [@auzanneau2020feasibility]. It judged the 5.5 to 6.0 band
case by case [@auzanneau2020feasibility].

Where RNA fusion sequencing is in clinical use, how the result reaches the
clinician is not standardised. Of the 17 laboratories surveyed, 41 per cent (7)
integrated fusion reporting into the overall pathology report for every tumour
histology tested [@stockley2023consensus]. A further 24 per cent (4) did so for
certain histologies only [@stockley2023consensus]. The group reached no consensus
on how such a report should be formulated [@stockley2023consensus]. The same
survey asked what a laboratory does with a specimen below the assay's validated
input. Sixty-five per cent (11 of 17) used 10 to 30 nanograms of RNA
[@stockley2023consensus]. For a challenging specimen with no alternative tissue,
71 per cent (12 of 17) said they would run the assay at the lower validated input
limit [@stockley2023consensus]. They would then caveat a negative result, or seek
confirmation of a positive one [@stockley2023consensus].

Each of those figures is a property of a workflow. The costs are one
institution's, the turnaround figures belong to a pathway and to a panel, and the
integrity threshold decides which specimens are sequenced at all. Where splicing
itself reaches a clinical report, the evidence behind it is thin. Positive
agreement for the single approved splice-variant claim rests on three samples.
The approved route to one splicing biomarker reads DNA and infers the rest. The
one assay whose result is a transcript form is called promising rather than
established, and its prospective series ran to 45 patients.
