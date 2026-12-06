### Leader features track translation efficiency {#sec-leader-efficiency}

Choosing between two start sites gives two isoforms of one gene with a
distinguishing stretch of leader [@wang2016alttss]. Measuring how hard each
start-site isoform was being translated in mouse fibroblasts found 4,153 of
9,951 expressed genes initiating at more than one site [@wang2016alttss]. Of
those genes, 745 translated their isoforms at detectably different rates
[@wang2016alttss]. The direction of the difference was consistent. The isoform
carrying the longer untranslated leader was generally the one translated less
efficiently [@wang2016alttss].

Among mouse fibroblast gene pairs whose longer start-site isoform was
translated less efficiently, an upstream open reading frame sat in the leader
segment that distinguishes the two isoforms in 85.5 per cent of cases
[@wang2016alttss]. The comparison was with the remaining pairs in the same
data, where the figure was 30.2 per cent [@wang2016alttss]. The shortfall
deepened as the number of such reading frames rose [@wang2016alttss]. The
repression was confined to canonical start codons. Upstream reading frames
beginning at AUG and out-of-frame upstream AUGs depressed the main frame, and
in-frame upstream AUGs did not [@wang2016alttss]. Upstream frames beginning at
CUG, GUG or UUG had no detectable effect at all [@wang2016alttss]. Those codons
accounted for more of the upstream initiation the footprints found
[@wang2016alttss].

Structure in the leader pointed the same way. The feature was a stable fold in
the first fifty nucleotides after the start site, present in only one of a
gene's two isoforms [@wang2016alttss]. The isoform carrying it was translated
less well [@wang2016alttss]. A fold further from the cap had a much weaker
association [@wang2016alttss]. The features were then ranked as single
predictors of how differently two start-site isoforms of a gene were translated
[@wang2016alttss]. The count of upstream reading frames explained 35.5 per cent
of the variance, and the difference in leader length 35.1 per cent
[@wang2016alttss]. Out-of-frame upstream AUGs managed 3.7 per cent and cap-
proximal structure 3.5 per cent [@wang2016alttss]. All the features together
reached 57 per cent on the training pairs, but only 45 per cent on average on
held-out pairs [@wang2016alttss]. The lower figure is the one measured on pairs
the model had not been fitted to, and it leaves the rest of the difference
between two isoforms unexplained.

Every leader feature that study identified acted to repress rather than to
enhance [@wang2016alttss]. Those authors stated that the work was done in fast-
growing fibroblasts [@wang2016alttss]. Whether the result generalises they left
to later work in other cell types and conditions [@wang2016alttss]. They also
checked the other end of the transcript. Splitting the multi-start genes by
whether they also had one or several poly(A) sites gave 1,841 single-site and
1,767 multi-site genes [@wang2016alttss]. A similar share of each, 353 and 289,
showed significantly different translation between their start-site isoforms
[@wang2016alttss]. Every figure above comes from how leader features and
translation rates line up across gene pairs in one cell type, and none of them
measures protein.

### One system where the tail outweighed the leader {#sec-tail-against-leader}

The sharpest result in the other direction comes from one human study. Except
where another study is named, everything in this part is that one study's, so
its findings are not separate confirmations of one another. Transcript isoforms
were separated by how many ribosomes they carried, by fractionating a polysome
profile and reconstructing the isoforms in each fraction [@floor2016tripseq].
In a human cell line, with the isoforms resolved by a different method, the
leader features ran the other way [@floor2016tripseq]. There was no significant
relationship between leader length and ribosome loading [@floor2016tripseq].
Predicted structure at the cap was higher, not lower, in the better-loaded
isoform of a gene [@floor2016tripseq]. Upstream reading frames behaved
inconsistently in that dataset as well. Ones starting at AUG were enriched
among both the best and the worst loaded isoform clusters [@floor2016tripseq].
Ones starting at other codons were enriched only among well-loaded isoforms
[@floor2016tripseq]. Those authors called the pattern complex and idiosyncratic
[@floor2016tripseq].

The two sets of leader results are not two values of one quantity. One ranks
leader features against a difference in translation efficiency between start-
site isoforms of a mouse gene. The other ranks them against ribosome loading on
isoforms reconstructed from polysome fractions of a human line.

In those human cells the tail carried the strongest signal rather than the
leader [@floor2016tripseq]. The poorly loaded isoforms had a mean three-prime
untranslated region of 1,551 nucleotides, against 982 for the well-loaded ones
[@floor2016tripseq]. Each feature was tested over a set of between 569 and
6,491 same-gene isoform pairs [@floor2016tripseq]. AU-rich elements, and sites
for microRNAs actually expressed in that cell line, were enriched in the poorly
loaded isoform too [@floor2016tripseq].

A panel of five-prime and three-prime untranslated regions taken from those
isoforms controlled protein production from an unrelated gene in cells over a
hundred-fold range [@floor2016tripseq]. Two of four tested pairs of three-prime
untranslated regions, grafted onto an unrelated reporter, reproduced the
difference seen in the sequencing data [@floor2016tripseq]. The two that did
differed by factors of 35 and 44, for NAB1 and RICTOR [@floor2016tripseq]. The
other two pairs also differed by about two kilobases each, yet gave protein
output that could not be told apart [@floor2016tripseq]. Four pairs is a small
test, and within it length alone did not decide the outcome.

The same reporters then separated the two ends of the transcript. Tested in
five cell lines, luciferase output from the leader reporters was alike in kind
across all six conditions [@floor2016tripseq]. The one stated exception was a
narrowed gap between the two RICTOR leaders [@floor2016tripseq]. Output from
the tail reporters varied considerably between those cell lines
[@floor2016tripseq]. Those authors attribute that to microRNAs and other tail-
binding factors differing between cell types, where initiation factors are
uniformly abundant [@floor2016tripseq]. The five-prime regions that exerted
robust control between cell lines were a selected subset of that panel, while
the three-prime regions could confer cell-type-specific expression
[@floor2016tripseq].

Wang and colleagues addressed the conflict head on [@wang2016alttss]. The
polysome-profiling study's conclusion that the tail dominates agreed with
neither their own mouse fibroblast result nor the earlier fibroblast survey of
tails [@wang2016alttss]. They noted that the cell types differ
[@wang2016alttss]. They judged the likelier cause to be how the isoforms were
quantified [@wang2016alttss]. The two fibroblast studies measured isoform
abundance directly from the transcript ends, where the polysome study inferred
isoforms computationally [@wang2016alttss]. That explanation comes from one of
the laboratories whose results are in dispute.

### The tail choice does little genome-wide {#sec-tail-genomewide}

Measured genome-wide in one mouse cell line, the choice between a near and a
far polyadenylation site shifted stability and translation only slightly, and
in opposite directions [@spies2013utrisoform]. Significant stability
differences between a gene's near and far isoforms turned up for 318 genes
favouring the near isoform and 215 favouring the far one
[@spies2013utrisoform]. The median half-life of near isoforms exceeded that of
far isoforms by only 7.5 per cent [@spies2013utrisoform]. The half-lives of a
gene's two isoforms correlated at a Spearman coefficient of 0.74 overall, and
0.80 among the better-expressed half [@spies2013utrisoform].

Translation ran the opposite way and was smaller still. Far isoforms were
significantly better translated across 4,298 tandem pairs, and across the 851
most highly expressed of them [@spies2013utrisoform]. Median translation rates
for near and far isoforms differed by less than 3 per cent
[@spies2013utrisoform].

Those authors put the share of genes affected at roughly 15 per cent of tandem-
tail genes with significantly different stabilities [@spies2013utrisoform].
They said that the large consequences reported for selected genes in particular
contexts are real, but are not the norm in those fibroblasts
[@spies2013utrisoform]. Within the same data the element of greatest implied
influence was the microRNA complementary site [@spies2013utrisoform]. Its
presence went with 32 per cent repression at the level of stability, and 4 per
cent at the level of translation [@spies2013utrisoform]. That influence is
inferred from the range of alternative tails rather than measured one element
at a time [@spies2013utrisoform].

The negative arrives with an argument for taking it seriously. Those authors
argued that it is not a failure of detection [@spies2013utrisoform]. It rests
on the measured correlation between the half-lives of a gene's two isoforms,
they say, rather than on an absence of signal [@spies2013utrisoform]. Any
imperfection in the method, they argued, would have made the two isoforms look
less alike [@spies2013utrisoform]. On their account that would have overstated
rather than understated the consequence of the choice [@spies2013utrisoform].

They then extrapolated from a structural fact about the tails themselves. Less
than 35 per cent of three-prime untranslated region sequence in those cells is
shared across all of a gene's tandem isoforms [@spies2013utrisoform]. They saw
no reason to think regulatory elements concentrate in the shared part
[@spies2013utrisoform]. On that premise the small effect of the unshared part
implied something larger [@spies2013utrisoform]. Most control of stability and
translation in those cells would then sit in the leader or the coding sequence
instead [@spies2013utrisoform]. That is an inference from the measurement
rather than a second measurement. Their own summary of the measurement was
deflationary in the same direction. In that cell type the part played by three-
prime untranslated sequence, where it differs between a gene's isoforms, was
small beside the contribution of other regions of the transcript
[@spies2013utrisoform]. The reason they give is that both decay rate and
translation rate came out highly correlated between a gene's near-site and far-
site isoforms [@spies2013utrisoform].

The same paper also set its result against the two earlier reports it
contradicted. At both of the two genes it shared with the earlier human report
the near isoform was better translated [@spies2013utrisoform]. Those authors
call that agreement in kind [@spies2013utrisoform]. Only one of the two also
had the more stable near isoform [@spies2013utrisoform]. Agreement with the
earlier lymphocyte report was poor for four of the five genes the two had in
common [@spies2013utrisoform]. They attributed the mismatch to the cell types,
fibroblasts against primary lymphocytes [@spies2013utrisoform]. They raised the
possibility too that the human and mouse versions of a gene are regulated
differently [@spies2013utrisoform]. Two genes and five genes are what those two
comparisons rest on.

One further measurement at scale belongs here only with its own scope attached.
Naive and activated T cells from mouse and human were measured by three-prime
end sequencing together with quantitative mass spectrometry
[@shortening2014tcells]. The shortening of three-prime untranslated regions
there was generally not matched by a corresponding change in messenger RNA or
protein level [@shortening2014tcells]. The shortening itself was conserved
between the two species, but the particular isoforms were not
[@shortening2014tcells]. Orthologous genes did not express similar mixtures of
them [@shortening2014tcells]. Those are T cells of two species, not the one
mouse cell line measured above, and the two do not form one series.
