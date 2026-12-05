## Poly(A) site calls disagree between tools {#sec-apa-methods}

Cell-type figures of the kind @sec-sc-apa reports rest on a decision about
where a transcript ends. A benchmark of ten single-cell polyadenylation callers
divides them in two. One kind calls peaks on piled-up read ends, with no prior
list of sites. The other leans on an existing poly(A) site annotation. It keeps
only the peaks that annotation confirms, or filters annotated sites for read
support [@bi2026benchmarking]. Such an annotation is itself a built object. One
widely used atlas was rebuilt from 10x Genomics single-cell data, using only
reads with a non-templated poly(A) tail and clustering closely spaced cleavage
sites into one. Its authors judged single-cell data too sparse to quantify site
usage robustly in individual cells. They pooled samples by tissue of origin and
published tissue-level catalogues instead [@moon2024polyasite].

Reading the cleavage site off the read itself is the direct route, and a rare
one. Fewer than 15 per cent of read-2 alignments in that benchmark's single-end
datasets carried a soft-clipped poly(A) stretch. About 35 per cent of
Microwell-seq reads span the cleavage site [@bi2026benchmarking]. An artefact
pushes site counts the other way. One benchmarking group identifies
internal priming as the source of most intronic reads in these libraries, and
as a source of spurious sites, false intronic polyadenylation above all. In it
an oligo-dT primer anneals to an A-rich stretch inside an RNA or cDNA rather
than to the poly(A) tail. The defence is to drop a called site that has an
A-rich stretch downstream, and those authors, writing in a preprint, warn that
removing such sites too aggressively discards real ones [@zhao2024guidelines].
One study discarded an intronic peak when seven consecutive adenines lay
between 1 and 200 nucleotides downstream of its 3' edge [@qiang2024lymphoid].
On 10x Chromium 3' libraries, polyApipe flagged about a fifth of its own peaks
as mispriming products, and those authors kept them because the flagged peaks
intersected annotated sites [@chamberlin2024avidity].

Put one input through several of these tools and the outputs barely overlap.
Across 25 real 3'-tag datasets, and after pooling calls lying within 24
nucleotides of one another, most sites were found by a single method and very
few by all ten. An agreement score that would be 1 if every method returned the
same set ran from 0.08 to 0.21 [@bi2026benchmarking]. The total number of sites called
diverges as widely. On one 10x Chromium dataset, in a preprint, three callers
returned 92,598 sites for scAPAtrap, 28,367 for SCAPE and 15,252 for Sierra
[@zhao2024guidelines]. The disagreement reaches event counts as well. On one
dataset of embryonic mouse dorsal cortex, MAAPER reported 5705 genes with
differential polyadenylation between radial glia and neurons, and Infernape
reported 581. Yet 544 of Infernape's 581 appeared in MAAPER's list, while 4592
of MAAPER's were called by none of the five other methods tested
[@kang2023infernape]. One list nearly containing the other is not two lists at
odds. Two methods sit a factor of roughly twenty apart on how many terminal
exons change length on T cell activation. That comparison reanalysed the mouse
dataset of Pace and colleagues, processed with Cell Ranger (see @sec-sc-apa).
SCUREL found 261 of 9099 tested terminal exons changed, and scAPA, on the same
cells as those authors annotated them, found 14. On mouse spermatogenesis data
the two agreed on direction and differed only in scale, 2060 terminal exons
against 171 events [@burri2021shortening].

Each of these evaluations scores the calls against a stand-in for the truth,
and the stand-ins are not one quantity. One is the canonical poly(A) signal in
the 50 nucleotides upstream. Over 80 per cent of the sites scraps, polyApipe,
scUTRquant and MAAPER called on human and mouse data were signal-supported.
scAPA, SCAPE and Infernape returned a lower signal-supported proportion than
those four [@bi2026benchmarking]. A second is a sequence-based classifier,
applied in the same benchmark to the sites one method found alone and no
annotation confirmed. Over 62 per cent of those from SCAPE and from scAPA
carried no poly(A) signal, and only about 20 per cent scored positive. Over 52
per cent of polyApipe's carried a signal [@bi2026benchmarking]. A third,
reported in a preprint, is concordance with a reference merged from PolyA_DB,
PolyASite 3.0 and GENCODE v44, on spatial data from several human tissues.
There scAPAtrap called the most sites, and only about 75 per cent of them
matched that reference. SCAPE called slightly fewer, and over 90 per cent of
its sites matched [@jiang2025spatialapa]. The two readings of SCAPE do not
contradict each other. The classifier figure covers only sites no other method
called and no annotation held, and the concordance figure covers every site it
called.

One of the stand-ins is an experiment. Of 581 genes one single-cell method
called as differentially polyadenylated between radial glia and neurons, 104
were confirmed against bulk RNA-seq of cell types flow-sorted from the same
embryonic mouse forebrain [@kang2023infernape]. That count says nothing about
how many of the unconfirmed calls are wrong. Agreement is easiest to find where
it was already likely. For sites all ten methods found, pairwise correlations
ran above 0.9 for most of the methods, on those 10x Chromium datasets holding
enough high-confidence sites. A large share of the differential events each
method reported from single-cell data was absent from matched bulk 3' end
sequencing of the same system [@bi2026benchmarking]. A spatial result can also
inherit a single-cell one rather than be tested against it. One study measured
3' end usage in adult mouse brain both in single cells and in spatial data,
though not in the same brains, and did not test whether the two agreed. Its
cell-type labels came from the single-cell atlas and were transferred onto 10x
Visium spots, where the spatial events were then called [@kang2023infernape].
