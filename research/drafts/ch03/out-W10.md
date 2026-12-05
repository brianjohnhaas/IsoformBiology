## Protists and parasites {#sec-protists}

Most of what follows is architecture and prevalence rather than function, and
two cases are the exception. Spliced-leader trans-splicing and germline DNA
processing were taken earlier, in @sec-sl-trans-splicing and
@sec-dna-processing. It is worth saying at the outset that much of the
apicomplexan work in this chapter comes from one laboratory, which limits how
independent the agreement between those records is.

### A virulence phenotype with no named target {#sec-apicomplexan-regulators}

Deleting the splicing factor SR2 from *Toxoplasma gondii* cut the brain cyst
burden in infected mice by about 80 per cent, from roughly 216 cysts per brain
in wild type to 46 in the knockout, and complementation restored the wild-type
level [@wu2023sr2]. That is a splicing regulator behaving as a virulence
determinant, and it is as far as the evidence goes. The same knockout
converted from tachyzoite to bradyzoite at wild-type rates at every alkaline
pH tested, so the defect does not reproduce in culture, and the paper reports
no sequencing of the mutant [@wu2023sr2]. No transcript has been identified as
the intermediary between losing the factor and losing the cysts.

The kinases above those factors are similarly unresolved. Where humans and
Arabidopsis each carry families of SRPK and CLK paralogues, phylogenetic
assignment recovers a single SRPK and a single CLK in both *Toxoplasma* and
*Plasmodium falciparum* [@lee2021tgsr]. Knocking down the two *Toxoplasma*
kinases that phosphorylate SR proteins killed the parasite and changed
splicing widely [@lee2021tgsr]. The transcripts they affected did not match
those affected by deleting the individual SR proteins, so a kinase and its
presumed substrates do not share a regulon [@lee2021tgsr]. That is a warning
about reasoning from regulator to target, and the work is a preprint.

A splicing factor can also run the other way. In *Entamoeba histolytica*,
deleting an unusual domain from EhU2AF2 increased splicing and increased
virulence, both in culture and in animals, which is the opposite direction to
the *Toxoplasma* result [@gonzalezblanco2022u2af2]. The sign of these effects is
not a property of splicing regulators in parasites.

### Deleting a retained intron restores a flagellum {#sec-intron-deletion}

The strongest functional result in the parasites deletes an intron from the
genome. In the rodent malaria parasite *Plasmodium yoelii*, removing
*kinesin8b* intron 1 restored Kinesin8B protein to wild-type levels in
parasites lacking the splicing activator RBPm1 [@guan2024axonemal]. The same
trick worked for PF16 intron 1 and for one further gene, with partial
restoration at a fourth [@guan2024axonemal]. Structure came partly back along
with the protein. Male gametocytes lacking RBPm1 built no intact axonemes at
all, and removing *kinesin8b* intron 1 recovered a minority with recognisable
microtubule arrangements [@guan2024axonemal]. Removing PF16 intron 1 as well
gave a further gain [@guan2024axonemal]. That remains far short of the 93 per
cent of wild-type axonemes that are normal, which is what one would expect if
the programme has other members [@guan2024axonemal].

Splicing also separates the sexes in a related parasite. Ablating the
male-gametocyte SR protein PbSR-MG in *Plasmodium berghei* changed splicing in
about a tenth of male-gametocyte genes. The same ablation changed 3.9 per cent
of female genes and 0.90 per cent of asexual-stage genes
[@yeoh2019stagedifferentiation]. It altered the expression level of just 0.5
per cent of genes, which separates the splicing effect from a transcriptional
one [@yeoh2019stagedifferentiation]. The consequence of losing it is a failure
of transmission. Knockout male gametocytes almost never exflagellated where up
to 36 per cent of wild-type males did, and the few gametes released were close
to immotile [@yeoh2019stagedifferentiation]. Mosquito oocyst numbers fell even
when equal numbers of ookinetes were fed [@yeoh2019stagedifferentiation].
Supplying the full-length gene on an artificial chromosome reverted both
defects [@yeoh2019stagedifferentiation]. The gamete fusion factor HAP2 shifts
its own splicing as male gametocytes form, with relatively more transcripts
retaining a longer first intron than in blood stages, which is a correlation
rather than a test [@yeoh2019stagedifferentiation].

How much splicing these parasites do at all depends on what is counted.
*Plasmodium falciparum* is not the intron-poor organism it is often taken for,
since over half its genes carry predicted introns. Gene-model-independent
analysis of the blood stages added 977 previously undocumented canonical
splice junctions, an 11 per cent increase on the annotation
[@sorber2011plasmodium]. Direct long-read sequencing of native RNA put the
share of expressed genes carrying at least one retained intron at 70.22 per
cent in *Toxoplasma* and 44.33 per cent in *P. falciparum*
[@lee2021apicomplexan]. The proportions held when the analysis was restricted
to genes with ten or more reads [@lee2021apicomplexan]. Those figures are
retention over expressed genes in one experiment rather than an alternative
splicing rate, and the gene counts behind them are small. They should not be
read beside the plant percentages earlier in this chapter. Matched short-read
data from the same study found retention the nanopore data missed, 1,272
events in 856 Toxoplasma genes and 2,008 events in 1,117 Plasmodium genes,
which those authors attribute to nanopore read depth [@lee2021apicomplexan].
Retention there is not a trickle at the edge of detection. In more than half
their transcripts, 808 *Toxoplasma* genes and 162 *P. falciparum* genes keep a
genuine annotated intron [@lee2021apicomplexan]. The gap between the two
species tracks intron number, since *Toxoplasma* averages 4.5 introns per gene
against 1.5 in *Plasmodium* [@lee2021apicomplexan]. Most of it is unlikely to
be making protein. More than seven in ten intron-retaining reads from either
parasite terminate prematurely by the 55-nucleotide rule, which those authors
read as a route to transcript turnover [@lee2021apicomplexan]. *Toxoplasma*
also shows what the method does to the answer. Junction-level counting that
deliberately ignores intron retention put alternative splicing at 22.6 per
cent of annotated genes in uninduced parasites, against roughly 5 per cent
from earlier studies built on reconstructing transcript models
[@yeoh2015toxoplasma]. The organism did not change between those two numbers.
Those authors add that detection depends heavily on sequencing depth, and that
their own data probably captured well under half of all junctions
[@yeoh2015toxoplasma]. That work comes from the same laboratory as the
SR-kinase and nanopore results above.

### Regulation or error, argued over one ciliate {#sec-ciliate-noise}

Ciliates run splicing close to its physical minimum. Every *Paramecium* intron
falls in a narrow 25 to 45 base pair range, among the shortest known anywhere.
Those authors read that as a functional limit for spliceosomal recognition
[@bondarenko2016ciliate]. The group differs internally in how much splicing it
does. Average introns per gene run 1.6 to 2.3 in *Paramecium* and *Oxytricha*
but 4.8 in *Tetrahymena* [@bondarenko2016ciliate]. The alveolate ancestor is
reconstructed as intron-rich, so the intron poverty is loss rather than
inheritance [@bondarenko2016ciliate]. Deep sequencing across growth,
starvation and conjugation put alternative splicing in *Tetrahymena* at 1,474
events over 1,286 genes, 5.2 per cent of the gene set [@xiong2012tetrahymena].
Intron retention was the largest class, and 172 of those genes were spliced
differently in only one life-cycle stage [@xiong2012tetrahymena].

What that retention means is disputed, in the same organism. The coupling
itself is not in question. *Paramecium*'s tiny introns are under
selection to put a stop codon in frame if they are left in
[@translational2008intronsplicing]. Knocking down both UPF1 genes showed that
the decay pathway removes a substantial part of the unspliced fraction
[@translational2008intronsplicing]. Whether that coupling is regulation or a
way of absorbing splicing that is not very accurate is the open question, and
the second study answers it the second way. A test
built on the premise that mis-splicing costs more in highly expressed and
intron-rich genes concluded that 92 to 98 per cent of the splice variants seen
at median expression in *Paramecium* are mistakes [@saudemont2017missplicing].
That pattern held in cells with the decay pathway disabled, which is what
makes it hard to answer, since a regulatory interpretation would predict the
relationship to depend on decay [@saudemont2017missplicing]. No ciliate
splice isoform has been given a function in this corpus, which is itself
worth recording.

### An oomycete effector that keeps its intron {#sec-oomycete}

One case outside the animals, plants and fungi comes close to the standard of
the best plant examples, with two qualifications that matter. An oomycete
turns a transporter gene into a secreted effector by leaving an intron in.
When intron 1 of the *Pseudoperonospora cubensis* gene Psc_781.4 is retained,
a stop codon comes into frame. The transcript then encodes a 132-amino-acid
protein that keeps a signal peptide and an RXLR motif, while losing the EamA
transporter domain that its 332-residue *Phytophthora infestans* orthologue
retains [@savory2012oomycete]. The two isoforms differ in what they do to a
plant. Expressing the intron-retained short form in *Nicotiana benthamiana*
produced chlorosis across the whole infiltration zone within two days, and
dead tissue by seven [@savory2012oomycete]. The fully spliced long form of the
same gene produced no cell death at all, and neither did the *Phytophthora*
orthologue [@savory2012oomycete]. The assay is heterologous expression in a
surrogate host rather than the pathogen on its own host, so it establishes an
activity difference rather than a requirement for virulence
[@savory2012oomycete]. The infection-induced expression reported for the gene
was measured by a method that could not distinguish the two isoforms from each
other [@savory2012oomycete].
