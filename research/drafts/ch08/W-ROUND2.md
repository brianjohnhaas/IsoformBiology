# 08-singlecell-spatial: writer input
# Built by scripts/writer_input.py from research/08-singlecell-spatial.yml
#
# The audit quotes and line anchors are withheld by design. Write from the
# CLAIM sentences, which are already this project's own prose.
#
# PREPRINT on the header line means the source has not been through peer
# review. Say so in the prose, as the rest of the book does, rather than
# presenting the number as settled.
#
# A NOTE is the research pass's own commentary on the record above it. It is
# NOT citable and NOT a source. Use it to decide what a sentence may not say.
# A number, a date or a qualifier that appears ONLY in a note or a lead must
# not appear in your prose. If you want one, say so in your hand-back and
# leave it out.


# ROUND TWO. These 56 records did not exist when you were dispatched. They are
# the promotion pass's answer to the findings you correctly left alone, and they
# are already merged into the research file and covered by the gates.
#
# Records 341 to 360 were relayed to you in a message and you used them. Records
# 301 to 340 were not: two promotion agents finished after you had started, and
# the orchestrator failed to pass their results on. That is why your hand-back
# lists these relations as still open. They are not.


## The one laboratory behind four of this chapter's sections

[SCS-301] @lebrigand2023spatial (2023) full_text conf=high
  CLAIM: The paper that supplies this chapter's spot-resolution figure
  describes two different pieces of mouse brain tissue in one publication: an
  olfactory bulb preparation and two sections cut across the left hemisphere,
  which it labels CBS1 and CBS2, so the slice that bounds spot-based
  measurement and the coronal data another group later reworked were reported
  together by one set of authors.
  NOTE (not citable): tier: scope of one publication, read from its own
  results text. Promotes the relation that the notes on SCS-221 and SCS-022
  state and no claim carried. SCS-221 takes its per-spot medians from the
  olfactory bulb part of this paper, and SCS-022 rests on a reanalysis of the
  CBS1 and CBS2 part: one paper, two tissue preparations, not two independent
  spatial experiments. SCS-023 is not part of that, although it shares the L34
  anchor: L39 of bio_8065490174b9 calls the short-read Visium material behind
  SCS-023 a separate sample with a reference of its own. This record states
  only what the cited line says. The project's own inference, which the
  chapter may carry as reasoning rather than as a cited finding, is that a
  chapter citing SCS-221 for the limit of spot-based measurement and SCS-022
  for a spatially variable gene count is drawing twice on the same material.

[SCS-302] @lebrigand2023spatial (2023) full_text conf=high
  CLAIM: Eight names sign the spatial isoform transcriptomics paper that
  supplies this chapter's spot-resolution bound, Kevin Lebrigand first, Pascal
  Barbry sixth and Joakim Lundeberg last.
  NOTE (not citable): tier: byline read directly from the document's own
  author line. Written because the overlap the chapter needs can only be
  anchored on this side of it. The imaging preprint bio_c5d1158a6fe7 carries
  no author line anywhere in content.lines: its byline exists in the corpus
  only in meta.json, surname-first, and its last two entries there are Barbry
  Pascal and Lebrigand Kevin, which is also what source.authors on SCS-235,
  SCS-236, SCS-237 and SCS-259 records. So the name-string overlap between the
  two papers is Lebrigand and Barbry, and it cannot be given a line anchor on
  the imaging side; SCS-304 establishes the same relation from the imaging
  paper's own text instead, which is stronger. The notes on SCS-235, SCS-236,
  SCS-237 and SCS-259 give the positions correctly, Barbry and Lebrigand being
  sixth and first here and the last two on the imaging preprint read
  surname-first, and this pass confirms that from the two documents. One
  caution for the chapter: the overlap is two of these eight names, and
  Lundeberg, last here, is not on the imaging byline at all, so the two papers
  are not one author list. Affiliations are printed at L4 to L6 of this
  document, Universite Cote d'Azur CNRS IPMC and KTH Stockholm, but
  content.lines preserves no mapping from an author to an affiliation, so the
  documents do not by themselves prove that two matching name strings are two
  matching people.

[SCS-303] @su2025splisosm (2025) full_text conf=high PREPRINT
  CLAIM: The preprint whose reanalysis produces the larger spatially variable
  gene count states in its results that the two adult mouse coronal samples it
  reworked, CBS1 and CBS2, came from the published SiT study it cites as its
  reference eighteen, and both of its reference lists give that reference as
  the 2023 Nucleic Acids Research paper of Lebrigand and colleagues, one of
  them printing its full eight-author byline including Pascal Barbry.
  NOTE (not citable): tier: dataset provenance stated by the reanalysing paper
  in its own results text, with the reference resolved in its reference lists.
  This is what lets the chapter say that the 150-against-61 comparison is two
  analyses of one other group's sections rather than a second spatial
  experiment. Shared anchor: L34 of this document also carries SCS-022 and
  SCS-023, which quote non-overlapping spans of it for different findings, the
  gene counts rather than the provenance; amended copies of both are in this
  file declaring the pair, as research/SCHEMA.md requires the declaration on
  every side. The document carries two reference lists, a numbered one at L321
  and an alphabetical one at L399 keyed [LBT+23]; the full byline is on the
  second. Read as a bioRxiv preprint. The project's own inference, not a
  claim: the reanalysing group shares no name with the data-producing group,
  so the analysis is independent of the data while the tissue is not.

[SCS-304] @mcandrew2026imaging (2026) full_text conf=high PREPRINT
  CLAIM: The imaging-based isoform preprint presents the earlier spot-based
  spatial long-read method as its own authors' earlier work: the first-person
  pronoun opening its cross-platform comparison carries a superscript citation
  to its reference twelve, and its reference list gives that reference as the
  2023 Nucleic Acids Research paper of Lebrigand and colleagues, which is the
  source of this chapter's spot-resolution bound.
  NOTE (not citable): tier: self-attribution in the citing paper's own text.
  The strongest form of this relation available anywhere in these documents,
  and it does not depend on matching name strings: the imaging group writes
  the spot-based paper into its own first person. It is therefore the record
  the chapter should cite when it needs to say that the spot-resolution bound
  and the imaging alternative come from one laboratory, with SCS-302 supplying
  the byline on the other side. The cited sentence also credits a second group
  for the same demonstration, so the first person covers reference twelve and
  not reference twenty-seven. Reference twelve is resolved on L39, the
  reference list, which gives it as Lebrigand, K. et al., Nucleic Acids Res.
  51, e47. Read as a bioRxiv preprint whose corpus posting date is a
  placeholder.

[SCS-315] @fu2025longcell (2025) full_text conf=high
  CLAIM: The mouse embryonic brain cells behind one of the Longcell paper's
  three heterogeneity estimates are not the Longcell authors' own measurement:
  the sentence that introduces them cites its reference nineteen, which its
  reference list gives as a 2020 Nature Communications paper by Lebrigand,
  Magnone, Barbry and Waldmann.
  NOTE (not citable): tier: dataset provenance stated by the reanalysing
  paper. Promotes the sentence that the notes on SCS-009, SCS-010, SCS-133 and
  SCS-295 all carry and no claim does. With SCS-316 it establishes that two of
  the three datasets under this one bibkey were produced by one laboratory, so
  three sentences resting on them are not three looks at tissue. The third
  dataset, the colorectal material, is the authors' own: L57 describes their
  processing of that sample and the methods at L96 their own Nanopore
  sequencing of its libraries. Shared anchor: L59,L158 is exactly the anchor
  of SCS-295, and L59 also carries SCS-133. The three quote non-overlapping
  spans for different findings, the splicing results against this provenance,
  and an amended SCS-295 declaring the pair is in this file; SCS-133 needs the
  same sentence added and the hand-back says so. The project's own inference:
  the analysis is independent of the data, the data are not independent of
  SCS-221, SCS-302 and SCS-304.

[SCS-316] @fu2025longcell (2025) full_text conf=high
  CLAIM: The olfactory bulb slice behind the Longcell paper's spatial results
  is another group's as well: its benchmark section credits the sequencing of
  that sample to Lebrigand and colleagues under its reference twenty-seven,
  which its reference list gives as the 2023 Nucleic Acids Research paper on
  the spatial landscape of isoforms in tissue sections.
  NOTE (not citable): tier: dataset provenance stated by the reanalysing
  paper. The companion to SCS-315, and the one that closes the loop on
  relation one: this is the same olfactory bulb preparation that SCS-301 shows
  was reported alongside CBS1 and CBS2, and whose per-spot medians are
  SCS-221. So the laboratory behind SCS-221 also supplied the material for
  SCS-010 and SCS-296, for SCS-295 through SCS-315, and for SCS-022 through
  SCS-303, and it signs the imaging preprint behind SCS-235 to SCS-259 through
  SCS-304. The same paper returns to this slice at L70 and L72, which SCS-010
  and SCS-296 cite for the results; this record cites the benchmark line at
  L45, which is where the provenance is stated and which no other record
  anchors.


## The shared author across the bimodality report and the artefact argument

[SCS-305] @buenabadnajar2020coverage (2020) full_text conf=high
  CLAIM: Three names sign the paper arguing that single-cell splicing
  bimodality is a coverage artefact, Nir Yosef second of the three, and the
  same document's reference list prints the eighteen-author byline of the 2013
  bimodality report it disputes with Yosef N in eighth place.
  NOTE (not citable): tier: byline read directly from the document, with the
  disputed paper's byline resolved in the same document's reference list.
  Promotes the relation stated in the notes on SCS-261 and SCS-266 and carried
  by no claim: the two sides of the chapter's central dispute are not two
  separate groups of people. What the documents support is a shared name
  string with a matching given name, which SCS-306 anchors on the other side;
  that two papers seven years apart share an author is this project's reading
  of it, not a sentence either document contains.

[SCS-306] @shalek2013bimodality (2013) full_text conf=high
  CLAIM: The report of bimodal expression and splicing in single immune cells
  carries eighteen names in its own document, Alex K. Shalek first, Nir Yosef
  eighth and Aviv Regev last, so the given name behind the initial in the
  later paper's reference list is the same.
  NOTE (not citable): tier: byline read directly from the document's own
  author line. The other half of the relation in SCS-305, and the reason this
  is a name match rather than a guess: both documents print Nir Yosef in full,
  not an initial. The caution this project has been wrong about in both
  directions still applies. Both documents print numbered affiliation lines,
  five here at L4 to L8, all of them Boston-area, and five at L4 to L8 of
  PMC7498265 of which three are the University of California, Berkeley while
  one is the Ragon Institute of MGH, MIT and Harvard, so the two lists are not
  disjoint. Neither document's content.lines maps an author to a numbered
  affiliation, so no institution can be attached to the shared name from
  either document. The documents therefore support a matching name string
  whose given name also matches; a researcher at a different institution seven
  years later is the ordinary reading and is this project's inference, not
  something either document states.

[SCS-307] @buenabadnajar2020coverage (2020) full_text conf=high
  CLAIM: The coverage-artefact paper names the work it argues against: its
  introduction attributes the conclusion that splicing is often bimodal among
  cells supposed to be alike to four single-cell studies, the 2013 report
  first among them.
  NOTE (not citable): tier: the disputing paper's own statement of whose
  conclusion it disputes. Answers the first half of the question the chapter
  has to settle before it can stage these two works against each other. The
  cited line names three further studies alongside the 2013 one, so the
  chapter should not write the dispute as a two-paper affair without saying
  that the 2020 argument addresses a literature. SCS-308 and SCS-309 answer
  the second half, which is whether the argument also reanalyses the 2013
  data.

[SCS-308] @buenabadnajar2020coverage (2020) full_text conf=high
  CLAIM: The disagreement is not only about interpretation: the methods of the
  coverage-artefact paper list six publicly available single-cell datasets
  that it analysed, and one of them is the 2013 study's own mouse
  bone-marrow-derived dendritic cells, eighteen cells of Smart-seq data under
  accession GSE41265, credited in that list to the 2013 study.
  NOTE (not citable): tier: the disputing paper's own account of the material
  it reanalysed. This is the distinction the chapter must make and currently
  cannot: the 2020 paper both argues against the 2013 conclusion and reruns
  its analysis on the 2013 cells. The quote is from the methods sentence at
  L75; the row identifying the dataset, its organism, its cell count, its
  protocol and its accession is on L83, which is a row of the methods table
  that the sentence introduces and not a figure caption. The note on SCS-013
  says that nothing new was measured, which stays true: reanalysis of someone
  else's cells is not a new measurement.

[SCS-309] @buenabadnajar2020coverage (2020) full_text conf=high
  CLAIM: Run on the dendritic cells of the study it disputes, the later
  paper's filtering criteria remove almost all of the bimodality: the row for
  those cells in its prevalence table covers 13 cells and 149 exons, of which
  51, or 34 per cent, counted as bimodal before those criteria were applied,
  while of the 27 exons retained afterwards only one still counted as bimodal.
  NOTE (not citable): tier: the disputing paper's own quantitative result on
  the disputed paper's cells. The sharpest available statement of what the
  2020 argument does to the 2013 observation, and it is a number the chapter
  can cite instead of a characterisation. Two cautions. The cell count differs
  between the two tables: this row counts 13 cells while the dataset row at
  L83 lists the dataset as 18, and the lines read do not say why, so the
  chapter must not present 13 as the study's cell count. And the column names
  are on L45, the table's header row, which is cited here with the data row;
  the table's title sits on L44 and is not an anchor for this record, since
  research/SCHEMA.md forbids building a claim on a caption. The words before
  and after filtering come from the body sentence at L43, which introduces
  this table and describes discarding the observations that failed the
  criteria and keeping, for each cluster, only exons with observations left in
  at least half the cells; the criteria themselves are set out at L38 and L39,
  a recovery minimum of ten mRNA molecules plus an expected splice-junction
  read count, and are not restated here. The quoted row is a table row rather
  than prose, which is why every figure in the claim is named against its
  column.


## The brain paper and the heart paper

[SCS-310] @boileau2022fulllength (2022) full_text conf=high
  CLAIM: Eight names sign the heart spatial isoform paper, Christoph Dieterich
  last among them, its acknowledgements thank a colleague for maintaining a
  computing cluster the authors call the Dieterich Lab's, and the postnatal
  mouse brain isoform atlas this chapter sets beside it is its reference
  eighteen.
  NOTE (not citable): tier: byline and acknowledgement read directly from the
  document. Promotes the relation stated in the notes on SCS-230 and SCS-257,
  both of which ask the chapter to carry it if it sets this heart work beside
  the brain results as separate laboratories. The acknowledgement at L61 is
  what makes this more than a name string on this side: the authors name a
  laboratory, and the initials they sign it with are the first and last
  author's. The first of its five numbered affiliations, cited here at L4, is
  a Heidelberg section of bioinformatics and systems cardiology, and SCS-311
  finds that same section name in the brain atlas's affiliation list. The
  reference-list entry at L98 shows the heart paper citing the brain atlas,
  but it stops after six names and so does not itself show the shared author;
  SCS-311 supplies the brain byline. The chapter should read the two together.

[SCS-311] @joglekar2021spatially (2021) full_text conf=high
  CLAIM: Thirty names sign the postnatal mouse brain isoform atlas, Anoushka
  Joglekar first and Hagen U. Tilgner last, with Christoph Dieterich
  eighteenth, a middle position rather than the senior one; its fifteenth
  numbered affiliation is a section of bioinformatics and systems cardiology
  at a Heidelberg university hospital, the same section name that heads the
  heart paper's affiliation list.
  NOTE (not citable): tier: byline read directly from the document's own
  author line, with positions counted on that line. This is the record that
  corrects the framing the chapter would otherwise inherit. The promotion list
  for this chapter describes the brain-against-heart contrast as being between
  two papers that share a senior author; the bylines do not say that.
  Dieterich is last of eight on the heart paper and eighteenth of thirty here,
  where the last author is Tilgner, so the relation is a shared author in a
  senior position on one side and a middle position on the other. The notes on
  SCS-230 and SCS-257 say only also an author, which is right, and the notes
  on SCS-015 and SCS-019 identify Joglekar and Tilgner as the group behind
  seven records here, which this line supports. The affiliation at L18 is what
  lifts this above a name-string match: the brain atlas lists the same
  Heidelberg section that heads the heart paper's affiliation list at its L4,
  and that section appears in the brain atlas on no other account. Neither
  document maps an author to a numbered affiliation in content.lines, so the
  chapter must not write that this affiliation is Dieterich's; that it is his
  is this project's inference from the two lists and from the acknowledgement
  at L61 of the heart paper. This document carries no author-contributions
  section and no acknowledgement naming a laboratory; a grep for both found
  neither.


## The two protocadherin primaries

[SCS-312] @hirano2012pcdhbetasingleneuron (2012) full_text conf=high
  CLAIM: A later single-Purkinje-cell protocadherin study treats both of this
  chapter's protocadherin primaries as its own authors' earlier work, calling
  the 2005 and 2006 results its previous analysis when it checks its new
  method's control gene against them.
  NOTE (not citable): tier: self-attribution in a third paper's own text. This
  is the best anchor in the corpus for the relation the notes on SCS-281 and
  SCS-282 assert, and it does not rest on name strings: a third study calls
  both primaries its own previous analysis. The same document also pairs the
  two at L16 and L41 without the possessive, and at L31 describes its method
  as based on a previously published method of its own. Shared anchor: L48 of
  this document already carries DSC-026 in research/02-animals.yml, which
  quotes a non-overlapping span of it for the monoallelic count. That record
  is in another chapter's file and outside this pass's remit, so the
  declaration here is one-sided and the hand-back flags it. SCS-313 supplies
  the two bylines from the same document's reference list.

[SCS-313] @hirano2012pcdhbetasingleneuron (2012) full_text conf=high
  CLAIM: The reference list of that later protocadherin study prints both
  primaries in full, ten names for the 2005 report and seven for the 2006 one,
  and four name strings stand on both, Esumi S., Hirayama T., Hirabayashi T.
  and Yagi T., with Yagi T. last on each.
  NOTE (not citable): tier: two bylines read from one document's reference
  list, which is the only place in the corpus that holds either of them. The
  notes on SCS-281 and SCS-282 state exactly this overlap of four names with
  Yagi last on both, and the notes are right: this pass confirms them from a
  citable line, where before they rested on Crossref metadata. The two
  primaries are abstract-only records in the corpus, 132137371 and 123334332,
  and neither their content.lines nor their meta.json carries any author list
  or journal, which is why the overlap has to be read out of a third document.
  A reference list abbreviates given names to initials, so this is a match of
  four surname-and-initial strings, not of four verified people; the strength
  of the relation comes from SCS-312, where a paper from that group claims
  both works as its own. The reference list of bio_6b4afd596f2e holds the same
  two entries at L124 and L154 but truncates each after six names, so Yagi is
  not visible there.

[SCS-314] @pcdh2006allelicgeneregulation (2006) abstract_only conf=high
  CLAIM: The second protocadherin primary frames itself as a continuation
  rather than an independent look at the locus: its abstract states that
  monoallelic and combinatorial expression patterns had already been found in
  single Purkinje cells for the Pcdh-alpha isoforms before saying what this
  study adds for the other exon groups.
  NOTE (not citable): tier: the follow-up study's own framing of what came
  before it, read from the abstract. Promotes the sentence in the note on
  SCS-282 that the abstract presents the work as following an earlier
  single-Purkinje-cell result. The abstract does not name the earlier study or
  its authors, so the identification of that result with SCS-281 comes from
  SCS-312 and SCS-313, not from this line. Shared anchor: this document is an
  abstract-only record whose whole text is L1, and SCS-282 cites the same line
  for the study's findings; the two quotes do not overlap and the findings
  differ, which research/SCHEMA.md allows, and an amended copy of SCS-282
  declaring the pair is in this file. No year is stated on the abstract line,
  so none is in the claim.


## The comparison refereed by one of its players

[SCS-321] @kang2023infernape (2023) full_text conf=high
  CLAIM: The head-to-head comparison that produced those two event counts was
  run by the group presenting the newer tool and not by a third party: the
  same paper introduces Infernape as its own method, and its methods section
  states that these authors themselves ran MAAPER, Sierra, scAPA, SCAPTURE and
  scAPAtrap at default parameters on the embryonic mouse cortex data and then
  made the differential comparison between glutamatergic neurons and radial
  glia.
  NOTE (not citable): tier: authorship and execution of a published tool
  comparison, read off the paper that reports it. Promoted for SCS-198, whose
  note carried this relation where no sentence could cite it. L7 is the
  abstract's "Here, we present Infernape", which is what makes one of the two
  compared tools theirs; L89 is the methods statement that they ran the other
  five themselves, reannotating every method's peaks with their own 3-prime
  UTR annotation files. The inference the chapter needs from this - that a
  comparison run by one competitor is not an independent test - is this
  project's, not the paper's; the paper makes no independence claim either
  way. One consequence for SCS-198 and SCS-213: the MAAPER numbers both
  records report are output these authors generated by running MAAPER, not
  counts MAAPER's own authors published. A within-document grep of the MAAPER
  paper (PMC8356463) for E14.5, La Manno, dorsal cortex and radial glia
  returns no match, so that paper does not report this dataset at all.

[SCS-322] @kang2023infernape (2023) full_text conf=high
  CLAIM: Only one side of that disagreement was settled by eye: those authors
  state that they inspected coverage plots and splice-junction reads for the
  events their own tool called and the rival missed, and concluded those were
  real, whereas the 5161 genes the rival called and their own tool did not
  were sorted instead against their own pipeline's criteria, 33 per cent set
  aside as not multi-peak genes, 42 per cent as expressed in too few cells and
  the remaining quarter as not significant under their own adjusted P-values;
  neither line states how many cases were inspected by eye.
  NOTE (not citable): tier: adjudication method of a tool comparison, as the
  comparing authors describe it. Shares L25 with SCS-198, which quotes the 80
  per cent and 4592 from the same line; the two records quote non-overlapping
  spans and state different findings, and the reciprocal declaration is owed
  on SCS-198. This record also corrects SCS-198's note, which says the
  comparing authors "judged the discordant cases by eye": by eye covers only
  the events their own tool found and the rival did not, and the much larger
  class was triaged at L26 by three thresholds of their own pipeline. The
  three classes are percentages of the 5161, and 33, 42 and 25 account for all
  of it. Note which number is which, because the two are easy to swap: 5161 is
  what MAAPER called and Infernape did not, 5705 minus the 544 shared, while
  the 4592 of SCS-198 is the smaller set that neither Infernape nor any of the
  other four tools called.


## The audit of a rival's intronic calls

[SCS-323] @kang2023infernape (2023) full_text conf=high
  CLAIM: The read-support audit of the rival tool's intronic calls was a step
  in establishing the auditing authors' own method, and it closes with a
  verdict for that method: the passage opens by saying they set out to test
  whether the rival-specific signals were genuine polyadenylation changes, and
  ends by stating that their own tool identifies biologically robust changes
  while the rival is sensitive in detection.
  NOTE (not citable): tier: provenance and framing of an audit, read off the
  auditing paper. Promoted for SCS-213, which prints the 55.1 per cent against
  10.3 per cent as a property of 3-prime-tag data. Shares L27 with SCS-213,
  whose quote is the percentages themselves; non-overlapping spans, different
  findings, reciprocal declaration owed on SCS-213. Two parts of SCS-213's
  note do not survive the check. The bylines are indeed those of two different
  groups, which SCS-324 and SCS-325 establish. But "the group audited is the
  one whose counts it disputes" misdescribes the object of the audit: per L89
  these authors ran MAAPER themselves at default parameters, and the MAAPER
  paper reports no analysis of this dataset, so what was audited is the rival
  tool's output as the auditors generated it. That is a sharper independence
  problem than the note states, not a weaker one, because the disputed counts
  and the audit of them have the same producer.

[SCS-324] @kang2023infernape (2023) full_text conf=high
  CLAIM: The paper reporting that audit carries nine authors whose affiliation
  block lists three units of one university, two departments and a
  neuroscience institute, and the four-name reference entry for the method it
  audits shares no name string with those nine, the single surname common to
  the two lists carrying a different initial in each.
  NOTE (not citable): tier: byline comparison inside one document, which
  prints its own author list at L3, its three affiliation lines at L4 to L6,
  all three the University of Chicago, and the audited method's authors in its
  reference list at L134. The shared surname is Wang: Jingshu Wang on the
  auditing byline against Wang R in the reference entry. SCS-325 reads the
  audited paper and resolves that second name to Ruijia Wang, at Rutgers and
  the Wistar Institute, so the two are different people and the two bylines
  and affiliation blocks have nothing in common; that cross-document
  comparison is this note's, not the claim's. Recorded separately from the
  audit itself because this project has twice been wrong about a shared name
  string, once concluding that two papers shared a laboratory when they shared
  no author, and a surname in common is exactly the case that produces that
  error.

[SCS-325] @li2021maaper (2021) full_text conf=high
  CLAIM: The audited method's own paper carries four authors, Wei Vivian Li,
  Dinghai Zheng, Ruijia Wang and Bin Tian, and an affiliation block of three
  lines, a school of public health and a medical school of one state
  university and a research institute in another city; the only author on it
  whose surname recurs in the auditing paper's byline is Ruijia Wang.
  NOTE (not citable): tier: byline and affiliations of the audited method's
  own paper, read to resolve a name string rather than to record a finding.
  The three affiliation lines are Rutgers School of Public Health at
  Piscataway (L4), Rutgers New Jersey Medical School at Newark (L5) and the
  Wistar Institute in Philadelphia (L6); the lines carry numbers but no author
  is mapped to one, so who holds which cannot be read. Read against SCS-324
  this makes the non-overlap a confirmed negative at the level of full names
  and institutions rather than of initials: the auditing byline's Wang is
  Jingshu Wang at Chicago, this one's is Ruijia Wang. New source to this
  project, so the author list and journal here were read from the corpus
  meta.json and should be put through scripts/resolve_metadata.py with the
  rest. The same within-document grep reported in SCS-321 found no E14.5, La
  Manno, dorsal cortex or radial glia anywhere in this document.


## The benchmark's own yardstick

[SCS-326] @bi2026benchmarking (2026) full_text conf=high
  CLAIM: Every affiliation line of that ten-tool benchmark is in one city:
  twelve lines naming a department of haematology at a children's hospital and
  a cancer institute at a medical college, both of one university there, and
  four provincial or ministry key laboratories in the same city, with Xingyu
  Bi listed first in the byline and Xiaohui Wu last.
  NOTE (not citable): tier: byline and affiliations of the benchmarking paper,
  recorded as the base against which every name comparison in SCS-327 to
  SCS-331 is made. The university is Soochow University and the city Suzhou;
  L4 and L10 are the department of haematology, L5 to L9 and L11 the cancer
  institute, and L12 to L15 four key laboratories. The lines carry no numbers
  and no author is mapped to one. No author is designated as corresponding
  anywhere in the document or in meta.json, so position in the list is all
  that can be read. This record exists because the chapter takes six figures
  from this benchmark (SCS-181, SCS-183, SCS-184, SCS-193, SCS-194, SCS-195)
  and none of them can state the benchmark's relation to what it ranks without
  it. One negative belongs here, from a check made in this pass and available
  for promotion if the chapter ever needs it: the only other benchmark-author
  name string in the ranked tools' reference entries is SCAPE's "He P" at
  L168, and the SCAPE paper at PMC9226526 writes that author out at L3 as Ping
  He against this paper's Danni He, with fifteen of its seventeen affiliation
  lines, L4 to L18, at a Sichuan University hospital in Chengdu and only L19
  and L20 elsewhere, so that near-miss is two people and not one.

[SCS-327] @bi2026benchmarking (2026) full_text conf=high
  CLAIM: One of the ten tools that benchmark ranks is cited there with its
  first author printed as Wu X, the surname and initial of the benchmark's own
  last author, and the benchmark deposits its reference datasets and its code
  in a repository under a GitHub organisation account named BMILAB; the paper
  declares no conflict of interest.
  NOTE (not citable): tier: relation between a benchmark and one of the tools
  it ranks, taken from the benchmark's own byline, list of methods, reference
  list, data-availability statement and conflict statement. The tool is
  scAPAtrap, placed among the ten as a de novo caller at L27; L167 is
  reference 21, printing "Wu X , Liu T , Ye C et al."; L146 gives the
  repository github.com/BMILAB/Benchmark_scAPA; L142 is the two words "None
  declared." under the conflict-of-interest heading at L141. The
  cross-document half is this note's: SCS-328 records that scAPAtrap's own
  abstract names github.com/BMILAB/scAPAtrap and SCS-332 that movAPA's names
  github.com/BMILAB/movAPA, so three of the tools in this benchmark's
  machinery are published from one organisation account, which is a
  documentary link and not an identity of persons. The reach of this
  particular relation is every ranking figure the chapter takes from the
  benchmark, because scAPAtrap is one of the ranked ten throughout.

[SCS-328] @scapatrap2021singlecell (2021) abstract_only conf=high
  CLAIM: The scAPAtrap paper's abstract states that the tool is distributed
  from a repository under a GitHub organisation account named BMILAB, and that
  the comparison establishing it was against two competing callers, scAPA and
  Sierra, which its authors report it beat on accuracy and sensitivity.
  NOTE (not citable): tier: what one ranked tool's abstract says about its own
  distribution and its own evaluation. This is the record that keeps the
  relation in SCS-327 a name-string match plus a shared organisation account
  rather than an identity of people, because the corpus holds this paper only
  as an abstract and that record carries no author list at all. How far the
  search went: lookup pmid 33142319 returned "No documents found", sql on the
  documents table with title ILIKE '%scAPAtrap%' returned nothing because that
  table covers PMC and the preprint servers only, and search -s abstracts on
  the title found this record at doc_id 17841435 at once. meta.json carries
  title, doi, pmid and pub_year and no authors and no journal, hence
  RESOLVE_FROM_DOI in both and a title-derived bibkey. The fullest printed
  author lists for this tool anywhere in these documents are the two five-name
  reference entries recorded in SCS-330. text_access is abstract_only: nothing
  beyond the abstract may be asserted from this source.

[SCS-329] @bi2026benchmarking (2026) full_text conf=high
  CLAIM: Where no known poly(A) site annotation existed, that benchmark built
  the ground truth for its quantification comparison with PolyAseqTrap or
  QAPA, and its reference list prints PolyAseqTrap's third author as Bi X, the
  surname and initial of the benchmark's own first author; those two lines are
  the only places in the document where that tool appears, so the step it
  serves is the proximal-against-distal usage comparison against bulk data and
  not the site-level evaluations.
  NOTE (not citable): tier: composition of a benchmark's yardstick, with the
  reference entry for the component that carries an author's name string. The
  scope is checked, not assumed: a within-document grep for the tool's name
  returns L53 and L189 and nothing else, so this component bears on SCS-195,
  whose 0.8 correlation against bulk 3-prime end data is computed exactly
  here, and not on SCS-183, SCS-184, SCS-193 or SCS-194. One quirk worth
  passing on: the same grep run case-insensitively as -niE "polyaseqtrap"
  returned "no matches found" for a token that is present on two lines, while
  the case-sensitive alternation found both, so a case-insensitive paperclip
  grep can produce a clean-looking false negative. L189 is reference 43,
  printing "Ye W , Cheng X , Bi X et al."; SCS-330 reads that paper's own
  byline, where the match is of full names and affiliations rather than of
  initials.

[SCS-330] @ye2026polyaseqtrap (2026) full_text conf=high
  CLAIM: The tool that supplied that ground-truth quantification was published
  by four authors, Wenbin Ye, Xin Cheng, Xingyu Bi and Xiaohui Wu, whose
  affiliation block names a department of haematology at a children's
  hospital, a cancer institute and three further key laboratories, all in one
  Chinese city, plus a division at the University of California, Irvine; its
  own reference list prints scAPAtrap's authors as five name strings, of which
  Wu X and Ye W are that paper's own last and first authors.
  NOTE (not citable): tier: byline, affiliations and one reference entry of
  the paper behind a yardstick component. Read against SCS-326 this is the
  strongest of the three name relations in the benchmark and stronger than the
  SCS-181 to SCS-195 notes say, and the comparison is this note's rather than
  the claim's: the byline here gives the benchmark's first and last authors as
  full names, Xingyu Bi and Xiaohui Wu, not as initials, and five of this
  paper's six affiliation lines name the same units as the benchmark's twelve,
  the department of haematology at L4, the cancer institute at L5, the MOE key
  laboratory at L7, the Jiangsu key laboratory at L8 and the paediatric
  haematology and oncology key laboratory at L9, with only the University of
  California, Irvine at L6 unmatched. Neither document maps individual authors
  to individual affiliations, and neither says the people are the same people,
  so "the benchmark scored tools against its own authors' tool" remains this
  project's reading of a full-name and institution match, and it is the
  reading the documents support. The reference entry at L138 reads "Wu X, Liu
  T, Ye C, Ye W, Ji G"; the Infernape paper prints the same five names at
  PMC10691540 L157, and these are the longest printed author lists for
  scAPAtrap in any of these documents. They extend the chain by one link and
  do not close it, since SCS-328 shows scAPAtrap's own paper is held here as
  an abstract with no author list. This source is already in the book at
  FND-337 under this bibkey, which is reused; that record cites L17 and this
  one does not overlap it.

[SCS-331] @bi2026benchmarking (2026) full_text conf=high
  CLAIM: That benchmark's reference site sets were taken from outside
  resources, GENCODE v44 and vM33, polyA_DB 3 and two published Arabidopsis
  studies, and lifted to common assemblies, but every method's calls were then
  annotated and harmonised with one tool, movAPA, which the benchmark cites
  with three printed names and et al., none of them one of its own authors'
  name strings.
  NOTE (not citable): tier: composition of the other half of a benchmark's
  yardstick. An earlier draft of this record called that half third-party in
  the claim; that word is withdrawn, because SCS-332 shows movAPA is published
  from the same GitHub organisation account as the benchmark's own code, and
  movAPA has the widest internal reach of any tool in this paper's machinery:
  L29 uses it to annotate every method's calls, L31 to build the reference
  sets and L54 to define proximal and distal sites. So this relation touches
  all six of the chapter's figures from this benchmark, where SCS-329's
  touches one. Two further qualifications. The reference entry at L181 reads
  "Ye W , Liu T and Fu H et al.", whose first name string matches
  PolyAseqTrap's first author but not the benchmark's Mengmeng Ye, and whose
  Liu T matches scAPAtrap's second printed name. L27 says the Arabidopsis
  reference annotations were custom-curated by these authors, which is a
  second place where the yardstick is partly theirs, with no name relation
  involved. The databases themselves, GENCODE and polyA_DB 3, carry no
  benchmark-author name string in their reference entries at L182 and L183.

[SCS-332] @movapa2021dynamics (2021) abstract_only conf=high
  CLAIM: The abstract of the tool that annotated and harmonised every call in
  that benchmark states that it is distributed from a repository under a
  GitHub organisation account named BMILAB, and that its own demonstration was
  on poly(A) site data from rice and from mouse sperm cells.
  NOTE (not citable): tier: what the abstract of a yardstick tool says about
  its own distribution. This is the record that makes SCS-331's relation
  documentary rather than a name-string guess, and it is the widest-reaching
  independence fact in this set: read against SCS-327, this tool and the
  benchmark publish from the same organisation account, and the tool is used
  on every call the benchmark evaluates, so all six of the chapter's figures
  from that benchmark are affected. The comparison is this note's; the claim
  states only what this document prints. The corpus holds this paper only as
  an abstract-only record whose meta.json carries title, doi and pub_year and
  no author list, so its full byline cannot be checked here and the printed
  three-name reference entry in SCS-331 is all there is; hence
  RESOLVE_FROM_DOI in authors and journal and a title-derived bibkey. How far
  the search went: lookup pmid 33258917 returned "No documents found", sql on
  the documents table with title ILIKE '%movAPA%' returned nothing because
  that table covers PMC and the preprint servers only, and search -s abstracts
  on the title found this record at once, which is the same sequence that
  found scAPAtrap in SCS-328.


## Two further readings of one poly(A) caller

[SCS-333] @bi2026benchmarking (2026) full_text conf=high
  CLAIM: That benchmark's own practical guidance says the tool in question
  detected more sites than others but at a high false-positive rate and should
  be used with caution, and it recommends polyApipe instead as the de novo
  caller that balanced sensitivity against accuracy best.
  NOTE (not citable): tier: a benchmarking group's own summary recommendation
  about a named tool. The tool is SCAPE. Promoted for SCS-201, whose note says
  two other sources read SCAPE the other way and whose claim, as the chapter
  uses it, implies that the two readings in the chapter are the only two. The
  measures are three different quantities and the chapter must say so:
  concordance of all called sites with a merged annotation in SCS-201,
  false-positive rate against reference sets here, and precision against a
  long-read ground truth in SCS-334. This verdict is not independent of
  SCS-183, SCS-184, SCS-193, SCS-194 and SCS-195, which are the same paper and
  the same runs, and the independence relations in SCS-326 to SCS-332 apply to
  it unchanged.

[SCS-334] @zhao2024guidelines (2024) full_text conf=high PREPRINT
  CLAIM: A separate benchmarking group, scoring six callers on four datasets
  that carry both short-read and long-read sequencing and using a poly(A) site
  matrix derived from the long-read data as its ground truth, also reads that
  tool as trading precision for recall: on spatial sections it found SCAPE
  identified the most sites at the cost of precision while Sierra was the most
  precise, and on the single-cell dataset of the same comparison SCAPE had the
  highest recall while scAPA was the most precise as the matching window
  widened.
  NOTE (not citable): tier: precision and recall of named tools against a
  long-read ground truth. Promoted for SCS-201 with SCS-333, and this is the
  fourth reading its note names. preprint: the lines read are bioRxiv's.
  Scope, which the chapter must carry: the precision verdict quoted is from
  the two 10x Visium sections, the single-cell half of the same line is more
  favourable to SCAPE, and L35 is where the six tools, the four paired
  datasets and the conversion of the long-read matrix into a site matrix are
  stated, together with the restriction of the comparison to genes all methods
  found. Whether this group has any authorship relation to the six tools was
  not checked beyond its two-name byline, which matches no first author of the
  tool papers read in this pass; SCS-188's note describes the ground truth as
  nanopore data sharing barcodes with the short-read libraries, which is a
  different line of the same document and not something L35 states. Shares L39
  with SCS-196, which quotes the site counts from it; non-overlapping spans,
  different findings, reciprocal declaration owed on SCS-196. A paperclip
  search while writing this record reported a published version of this
  preprint, Bioinformatics Advances 2026, doi 10.1093/bioadv/vbag147; the
  source block here keeps the preprint doi and the existing bibkey so the book
  does not acquire two bibkeys for one work, and the published version needs a
  pass of its own.


## The two counts from one shared mouse T cell dataset

[SCS-335] @burri2021shortening (2021) full_text conf=high
  CLAIM: The smaller of the chapter's two mouse T cell event counts was
  computed on data neither of its authors generated: they state that they took
  T cells sorted from the lymph nodes and spleen of four mice, three infected
  with a Listeria strain expressing ovalbumin and one naive, downloading them
  from GEO under accession GSE106268, and their reference list gives that
  dataset's source as a 2018 study of stemness in CD8 T cell fate commitment.
  NOTE (not citable): tier: data provenance of a reanalysis, stated in its own
  methods and reference list. Promoted with SCS-336 for SCS-199 and SCS-026,
  which the chapter prints two sections apart with no stated relation and
  which a reviewer judged a reader will take for an arithmetic error. L100 is
  reference 28, Pace et al. 2018 in Science, which both papers cite for this
  dataset. The two name different accessions from it, GSE106268 here and
  GSE106264 in SCS-336, and the GEO records reconcile that:
  /geo/GSE106268/meta.json is a SuperSeries of 16 samples described as
  single-cell RNA sequencing and H3K9me3 occupancy of CD8 T cells,
  /geo/GSE106264/meta.json is a subseries of 8 samples of naive and
  Listeria-specific CD8 T cells, and both carry pubmed_ids 29326266, which is
  the Pace paper. That is one published submission read through two entry
  points. It is not a claim here because GEO series have no doi and SCHEMA.md
  gives no source_type for them, so no gate would check it. What the two
  papers' own lines support is the study, not the sample subset: four mice are
  named here against eight samples in the other accession, whose titles
  include wild-type and Suv39h1-knockout animals, and neither paper states
  which samples the other used.

[SCS-336] @shulman2019celltype (2019) full_text conf=high
  CLAIM: The larger count comes from the same published study: that paper
  lists its mouse T cell input as one accession of that submission, downloaded
  as FASTQ and aligned with Cell Ranger 2.1.0 at default parameters against
  mm10, assigns cells to clusters as the original publications of its datasets
  had, describes the data in its results as profiling murine T cells in vivo,
  and gives that dataset's source in its reference list as the same 2018 CD8 T
  cell study.
  NOTE (not citable): tier: data provenance and processing of a published
  reanalysis, stated in its own methods and reference list. Pair of SCS-335,
  where the accession question is discussed. Shares L41 with SCS-026, which
  quotes the 1,958 and 970 cell counts and the 868 events from it;
  non-overlapping spans, different findings, reciprocal declaration owed on
  SCS-026. The cell-assignment clause is the one the chapter most needs when
  it prints the two counts together: here the clusters are the original
  publication's, while at PMC8594477 L22 the other group annotated the same
  study's cells itself with Seurat and obtained 1605 activated and 1535 naive
  against 970 and 1958 here. The aligner versions cannot be compared from the
  lines read: this paper names Cell Ranger 2.1.0 for these data, whereas
  PMC8594477 L54 names cellranger v5.0.0 for a human GRCh38 reference and says
  nothing about the version used for the mouse data. One inconsistency inside
  this source, noted because a reviewer will meet it: the figure caption at
  L42 gives the naive count as 1,978 where the body at L41 gives 1,958, and
  SCS-026 follows the body, which is right under the caption rule in
  SCHEMA.md.


## The reanalysis and the altered deduplication step

[SCS-337] @burri2021shortening (2021) full_text conf=high
  CLAIM: The twentyfold gap between those two tools is a gap between a method
  its reporters built and a method they ran: the same paper introduces SCUREL
  as a new approach of its own, distributes it from a repository under its
  last author's laboratory name, and obtained the other tool's numbers from
  runs it performed itself.
  NOTE (not citable): tier: authorship and execution of a two-tool reanalysis,
  read off the paper that reports it. Promoted for SCS-199 and SCS-200, where
  the twentyfold difference currently reads as a property of the two tools.
  L18 is where these authors present SCUREL as a novel approach of their own,
  L50 is their account of installing and running the other tool, and L67 gives
  the repository under the laboratory name matching the paper's second and
  last author, Zavolan; the document does not say who supervised the work and
  "senior author" would be an inference, so the claim says last author. The
  comparison being the newer tool's own is this project's reason for not
  reporting the gap as a neutral measurement; the paper itself frames the
  result as its method being more sensitive.

[SCS-338] @burri2021shortening (2021) full_text conf=high
  CLAIM: Before running the other tool those authors altered its
  duplicate-removal step, re-invoking the deduplication command it calls so
  that duplicates were collapsed per gene and per cell, on the stated ground
  that in that chemistry one RNA fragment can yield reads at different
  positions; they do not say what the change did to the counts.
  NOTE (not citable): tier: a modification one group made to another group's
  software before comparing the two, in that group's own words. Promoted for
  SCS-199, whose note carries it. The options given on the line are per-gene,
  per-cell and a gene tag. Nothing on this line or anywhere read in the
  document attributes the twentyfold difference to this change, and the
  chapter must not say it does; what the record licenses is that the two tools
  were not run as published. The options as stated change what counts as a
  duplicate, which is why the modification bears on a count of significant
  events at all.


## The two papers on protein-changing intronic polyadenylation

[SCS-339] @fansler2024quantifying (2024) full_text conf=high
  CLAIM: The paper that gives the 4113-gene intronic figure has Christine Mayr
  as its last author, lists the cancer biology and genetics programme of a New
  York cancer centre among its affiliations, deposits its complete pipelines
  in repositories under a GitHub organisation account named for that author's
  laboratory, and introduces the roughly 25 per cent of genes using intronic
  polyadenylation by citing five earlier references, one of which is the 2018
  immune-cell study of that same class of event.
  NOTE (not citable): tier: byline, affiliation, repository and citation
  relation of one of two papers the chapter uses as mutual support. Promoted
  for SCS-203 and SCS-217, whose notes carry the shared senior author and
  whose two figures the chapter pairs. The byline is at L3, the affiliation at
  L5 is the Cancer Biology and Genetics Program of Memorial Sloan Kettering
  Cancer Center, and reference 7 at L204 is the 2018 paper of SCS-217, cited
  at L10 among refs 5 and 7 to 10 for the roughly 25 per cent that this paper
  then measures itself at 4113 genes. So the earlier figure is part of the
  later paper's framing rather than an outside check on it. The cross-document
  comparison is this note's: SCS-340 prints the same programme's name and the
  same full name, Christine Mayr, in the other paper's byline. Neither
  document states that the two are one person, so one laboratory behind both
  figures is this project's reading of a full-name and institution match, and
  it is the reading the documents support.

[SCS-340] @singh2018intronic (2018) full_text conf=high
  CLAIM: The 2018 immune-cell paper carries Christine Mayr as its penultimate
  author and Christina Leslie as its last, names both of them as the holders
  of the grant that funded the work, and lists the same New York cancer
  centre's cancer biology and genetics programme among its affiliations; which
  of the two was the senior author of it is not stated anywhere in the
  document.
  NOTE (not citable): tier: byline, affiliation and funding statement of the
  second of the two paired papers. Pair of SCS-339. The byline is at L3 and
  the affiliation at L6 is the Cancer Biology and Genetics Program of Memorial
  Sloan Kettering Cancer Center, which is also one of the affiliations of the
  2024 paper; the affiliation block also lists a computational and systems
  biology programme at the same centre, the Tri-I programme at Weill Cornell
  and two Boston institutions, and no author is mapped to a line. The notes on
  SCS-203 and SCS-217 call Mayr a shared senior author; on this paper that is
  an inference, since the last position is Christina Leslie's and no statement
  of joint supervision or of a corresponding author appears anywhere in the
  document, which a within-document grep for jointly supervised, contributed
  equally and correspondence confirms. What the two records support without
  inference is a shared author and a shared institutional programme, which is
  enough to stop the chapter presenting the two figures as two groups'
  agreement. The initials in the funding statement, C.M. and C.S.L., match the
  byline's last two names and are the only place either document ties a person
  to a role.


## Scope and species qualifiers (already relayed to you, repeated for completeness)

[SCS-341] @hornebadovinac2008dynein (2008) full_text conf=high
  CLAIM: The epithelium whose apical localisation signal sits in an
  alternatively spliced coding exon is the follicle-cell layer of the
  Drosophila egg chamber, not a mammalian tissue. The mutations that opened
  the work came from a mosaic genetic screen of that layer, and the transgene
  series that placed the signal in one coding exon of stardust was expressed
  in those same follicle cells.
  NOTE (not citable): tier: identification of the species and tissue behind an
  existing record. This promotes the organism and the tissue out of the note
  on SCS-247, where no chapter sentence could cite them. It matters because
  the file's own leads record that no isoform-resolved apical-basal
  measurement in a mammalian epithelium was found, so an unqualified 'a
  polarised epithelium' set among mouse, rat and human systems asserts the
  thing the leads say is missing. L17 gives the screen and the species; L38
  gives the UAS-transgene series and states that it was read in the follicle
  cells, and also that the sdt locus makes several transcripts from at least
  three start sites plus alternative splicing. Neither line is the L14 that
  SCS-247 cites, so there is no shared anchor.

[SCS-342] @hornebadovinac2008dynein (2008) full_text conf=high
  CLAIM: In that follicle-cell epithelium the developmental switch is between
  oogenic stages: at stages 2 to 4 the stardust transcripts form punctate
  accumulations crowded against the apical surface, and at later oogenic
  stages they are spread evenly through the cytoplasm. The same paper reports
  the parallel change in fly embryos, where the transcripts are predominantly
  apical through the first half of embryogenesis and randomly placed after it.
  NOTE (not citable): tier: localisation of a gene's transcripts measured by
  fluorescent in situ hybridisation on ovaries, at two developmental windows.
  Not isoform-resolved, and this is a correction to how the finding might be
  read: the methods at L64 say the sdt probe was transcribed from an EST
  containing the whole sdt B sequence, so its fragments anneal along every sdt
  transcript except exon 3, and what L34 reports is where sdt transcripts as a
  class sit. The exon-3-specific and exon-4-to-6 probes that do separate the
  isoforms appear at L39, a figure legend. Promoted so that the chapter's
  phrase 'a developmental switch' can name what the switch is between.
  Deliberately held to what L34 states: the stage numbers for the unlocalised
  state, oogenic stage 10 and embryonic stages 11 and 15, appear in this paper
  only in the figure legends at L35 and L39, and a caption may not be the sole
  anchor for a fact. Same paper as SCS-247 and SCS-341.

[SCS-343] @joglekar2021spatially (2021) full_text conf=high
  CLAIM: The 40-exon set behind that agreement figure was defined by one of
  the two measurements it compares. Exons showing a region-specific difference
  were first isolated from the single-cell PacBio data with no correction for
  multiple testing, and the matching exons were then extracted from the
  spatial data, so the 85 per cent is concordance inside a set the single-cell
  result selected. The two sides also differ in chemistry, the spatial side
  being Oxford Nanopore and the single-cell side PacBio, and an exon that did
  carry alternative donor and acceptor sites was kept whenever more than 90
  per cent of the reads overlapping it mapped to that exon.
  NOTE (not citable): tier: description of the selection rule and the platform
  contrast, taken from the paper's methods. This promotes the pre-selection
  out of SCS-019's note, where the chapter could not cite it while opening its
  spatial section with that figure as a tissue test of a single-cell result.
  One correction to the note it promotes. SCS-019's note says the exons were
  picked 'for having no alternative donor or acceptor', which follows the
  authors' own one-clause summary at L67; the methods at L130 state the looser
  90-per-cent rule instead, so exons with alternative donors or acceptors were
  admitted when one dominated. The same line also says the comparison was run
  on exons rather than full-length transcripts because of the Nanopore error
  rate, roughly 200 bases of average length lost to truncation, and
  mis-mapping of overlapping splice sites, and it repeats the 85 per cent with
  n = 40. Joglekar, A. and Tilgner, H. U. sign SCS-014 to SCS-019, SCS-035 and
  this record alike.

[SCS-344] @joglekar2021spatially (2021) full_text conf=high
  CLAIM: The spatial side of that comparison is one 10x Genomics Visium
  section of mouse brain at postnatal day 8, so the measurement unit is a
  spatially barcoded spot and not a cell, and a single section is the whole of
  the spatial material behind the figure.
  NOTE (not citable): tier: platform and unit of measurement, read from the
  results line that reports the comparison. Promoted because the chapter
  prints this count beside one that does name its unit, and that one names
  cells, so an unlabelled count reads as cell-level. What a Visium spot holds
  is not stated in this paper; SCS-221 gives the 55-micrometre diameter with
  its median molecule and isoform load, and SCS-222 is the statement, by a
  group that includes this paper's last author, that the spot exceeds the
  average mouse brain cell and yields a pseudo-bulk reading over several
  cells. Shared anchor declared: this record and SCS-019 both cite PMC7815907
  L67, which is one results paragraph holding several findings. The quotes do
  not overlap, SCS-019 taking the concordance sentence and this record the
  sentence that names the platform and the section. SCS-019's note should
  carry the same declaration.

[SCS-345] @joglekar2021spatially (2021) full_text conf=high
  CLAIM: The cell-type identities drawn over the spots of that spatial section
  were not measured in it. A postnatal day 7 single-cell dataset served as the
  reference and its labels were carried onto the day 8 spatial barcodes by
  Seurat's anchor-based transfer at default parameters, within those barcodes
  that fell inside the hippocampus.
  NOTE (not citable): tier: description of the attribution procedure, taken
  from the methods. The reference is a short-read single-cell gene-expression
  dataset and the anchors are built on gene-level profiles, so this is one of
  the records that licenses the chapter's statement that every cell-type
  attribution in its spatial results passes through a model fitted to
  gene-level measurements. The others are SCS-226 for robust cell type
  decomposition, SCS-230 for stereoscope on the heart sections, and SCS-357
  for label transfer in the imaging study. Note that label transfer onto a
  barcode is not deconvolution into proportions; the common property is the
  gene-level input, not the operation, and the chapter should not call them
  the same thing.

[SCS-346] @su2025splisosm (2025) full_text conf=high PREPRINT
  CLAIM: The two brain sections reanalysed for that 150-against-61 comparison
  were produced by running Oxford Nanopore sequencing over cDNA from 10x
  Visium spatially barcoded slides, so both counts are counts over barcoded
  spots rather than over cells, and the reanalysing authors name throughput
  and data sparsity as the limits of that combination.
  NOTE (not citable): tier: platform and unit of measurement, read from the
  results line that reports the reanalysis. Promoted for the same reason as
  SCS-344: the chapter prints this count next to one that names cells as its
  unit. The lines read are a preprint. Shared anchor declared: this record and
  SCS-022 both cite bio_8065490174b9 L34, a results paragraph holding several
  findings. The quotes do not overlap, SCS-022 taking the 150-gene sentence
  and this record the sentence that names the platform. SCS-022's note should
  carry the same declaration. Same paper as SCS-023, SCS-242, SCS-353 and
  SCS-354.

[SCS-347] @westoby2018simulation (2018) full_text conf=high
  CLAIM: One annotation stood on both sides of that simulation benchmark. The
  reads were generated by RSEM from a reference it builds itself over the
  Ensembl release 89 transcriptome, with 92 spike-in sequences appended, and
  that same RSEM-built reference transcriptome was then handed to the
  quantification tools that needed one. Every isoform in the ground truth is
  therefore an annotated isoform, and an unannotated one cannot appear in the
  answer or in the truth.
  NOTE (not citable): tier: the benchmark's own reference-and-simulation
  design, read from its methods. This promotes the first half of the scope
  limit that SCS-122's note says the chapter must state, and which could not
  be cited while it lived in a note. The second half, that nothing stands in
  for technical loss, is at SCS-348 and SCS-349 in the authors' own words
  rather than as an inference. Same paper as SCS-122, SCS-123, SCS-348 and
  SCS-349.

[SCS-348] @westoby2018simulation (2018) full_text conf=high
  CLAIM: Those authors state the limit of their own design in one sentence: a
  simulation can never reproduce every feature of real data. They give their
  reason for using one anyway, which is that no ground truth can be obtained
  for real single-cell RNA-seq, so no other way of scoring a quantifier was
  open to them.
  NOTE (not citable): tier: practitioners' own statement of a limitation, from
  the discussion. Promoted so that the chapter can attribute the caveat rather
  than assert it, and so that a simulation result does not read as a general
  verdict on isoform quantification. Same paper as SCS-122, SCS-123, SCS-347
  and SCS-349; the same line also carries the authors' positive verdict, that
  four of the tools quantify single-cell isoforms to nearly bulk accuracy, so
  a chapter citing one must not drop the other.

[SCS-349] @westoby2018simulation (2018) full_text conf=high
  CLAIM: The closing recommendation of that benchmark is that an isoform
  quantifier built for single-cell data should be more conservative in calling
  an isoform expressed than the tools scored here were, and should model the
  technical noise of the assay explicitly.
  NOTE (not citable): tier: practitioners' own recommendation, from the
  conclusion. It is the citable form of the remark that handling of
  single-cell technical loss sits outside what this benchmark measured: the
  recommendation is addressed to future tools, so the tools scored here are
  ones that do not do it. Same paper as SCS-122, SCS-123, SCS-347 and SCS-348;
  the related statement at L54, that incorporating single-cell technical noise
  such as dropout would likely improve performance, is on a different line and
  is not cited here.

[SCS-350] @welch2016robust (2016) full_text conf=high
  CLAIM: That sensitivity and specificity test was scored on the data the
  model was fitted from, and the authors say so in one sentence: the spike-in
  transcripts added at known constant amounts across a set of cells of a
  previously published dataset were used both to calibrate the technical-noise
  model and to test the method's sensitivity and specificity, and no held-out
  subset of them is described.
  NOTE (not citable): tier: validation of a technical-noise model on its own
  training data, established from the authors' own sentence. Promoted because
  SCS-130's note rested this circularity on the figure legend at L36, and a
  caption may not be the sole anchor for a fact; L56 is body text in the
  results and states calibration and testing of the same spike-ins together. A
  within-document search of this paper for held-out, cross-validation,
  leave-one-out or independent-subset language returned nothing, so the
  in-sample reading rests on no split being described rather than on a
  statement that none was made. The note it promotes is otherwise correct: the
  same conclusion follows independently from L31 in the methods and L57 in the
  results, both of which describe fitting the gamma and dropout regressions to
  the spike-in data. The cells are not this group's: the dataset is Buettner
  and colleagues', cited as reference 9 at L56 and named at L58, and the
  number of cells is not given in the lines read. Same paper as SCS-130 and
  SCS-131.

[SCS-351] @fu2025longcell (2025) full_text conf=high
  CLAIM: Taking a consensus across the reads sharing a UMI is not by itself
  what lifts those constitutive-exon inclusion values. The paper is explicit
  that a cluster reduced straight to one representative sequence would still
  carry part of the misalignment, because inside a single cluster the wrongly
  mapped reads can outnumber the correct ones by chance. What the method adds
  is a correction that runs before any collapse: it ranks the isoforms in each
  cluster and picks a representative, sums an isoform-by-isoform attribution
  table over every cluster in every cell, and reassigns the reads of any
  isoform whose self-attribution falls below a threshold to the isoform it is
  most often attributed to. Only then are the clusters collapsed into
  consensus reads, with a majority vote where one still holds more than a
  single isoform.
  NOTE (not citable): tier: description of the operation, read from the
  methods section that defines it. This settles the contradiction between
  SCS-117's claim and SCS-117's note, and both were wrong, though not equally.
  The claim called the recovery deduplication, which it is not. The note
  called it a consensus across the reads sharing a UMI, which has the
  direction right, since the correction does run inside UMI clusters and a
  consensus is taken at the end of the step, but the mechanism incomplete,
  since the paper says a plain consensus would not have sufficed. The
  operative addition is population-level arbitration between rival alignments
  using UMI co-occurrence, and the same line says it is the UMI information
  that lets misalignment be told apart from real alternative splicing. Two
  cautions for the chapter. The 92 per cent is measured after the whole step,
  and no figure in the lines read separates what the reassignment contributes
  from what the collapse contributes. And the results summary of this step at
  L32 describes only the ranking and the representative choice, so the
  collapse and the majority vote are visible in the methods alone. SCS-117's
  claim, topic and note are amended in this file. The results line L33 agrees,
  attributing the move from 0.67 to 0.92 to the mapping correction step and
  noting that IsoQuant, which does not use UMI information to refine
  alignment, was most affected. Shared anchor declared: SCS-352 also cites
  L106, together with L31, with a non-overlapping quote.

[SCS-352] @fu2025longcell (2025) full_text conf=high
  CLAIM: A UMI does two separable jobs in that method. Counting molecules is
  the first: the putative UMI sequences are clustered inside a meta-isoform
  group, the set of isoforms reachable from one another by end truncation or
  by misalignment of a short internal exon, and each resulting cluster is then
  taken to stand for one original UMI and so for one RNA molecule. Arbitrating
  between rival alignments is the second, and it reads which isoforms share a
  cluster rather than how many clusters there are, so a molecule count and an
  alignment correction come out of the same barcode by different routes.
  NOTE (not citable): tier: description of the two uses the method makes of
  one barcode, read from the results summary of step 2 and the methods
  definition of step 3. Promoted because the distinction decides whether a
  chapter sentence may call the recovery deduplication, and it lived only in
  SCS-117's note. One consequence worth the chapter's attention: because the
  clusters are formed at meta-isoform-group level, which deliberately pools
  isoforms that differ only by truncation or by a mis-mapped short exon, a
  cluster's standing as one molecule is settled before the isoform it is
  credited to is. Shared anchor declared: SCS-351 cites L106 alone, and the
  quotes do not overlap, this record taking the molecule-of-origin sentence
  from L31 and SCS-351 the consensus sentence from L106. Same paper as
  SCS-010, SCS-116, SCS-117, SCS-119, SCS-128, SCS-133 and SCS-351.

[SCS-353] @su2025splisosm (2025) full_text conf=high PREPRINT
  CLAIM: The group introducing that sparse-count model also ran it over 24
  glioma samples taken from human patients, and called 306 genes spatially
  variable in their processing in the 11 long-read samples and 2,828 in the 13
  short-read ones, each at an adjusted p below 0.05 and with no cell-type or
  region annotation supplied to the test.
  NOTE (not citable): tier: the proposing method's own output on two published
  patient cohorts. It establishes that a spatial isoform measurement of human
  tumour tissue is present among this chapter's sources, and so contradicts
  the chapter's sentence that none appears, from inside a paper the chapter
  already cites three times. Read the counts as SCS-022's note reads the 150:
  they are the output of the method being introduced, with nothing outside it
  adjudicating, and the two arms are not comparable to each other, the
  long-read arm being scored on full-length isoforms and the short-read arm on
  3-prime end diversity. The lines read are a preprint. Cohort provenance is
  at SCS-354. Same paper as SCS-022, SCS-023, SCS-242 and SCS-346.

[SCS-354] @su2025splisosm (2025) full_text conf=high PREPRINT
  CLAIM: Neither glioma cohort behind those counts was produced by the group
  that analysed it. The long-read isoform quantifications, matched
  gene-expression data and region annotations were obtained from the authors
  of an earlier study because the raw sequence is restricted under human
  genetic resources regulations, and the short-read arm is 13 Visium samples
  of IDH wild-type glioblastoma downloaded from a public sequence archive,
  with their metaprograms and spatial annotations taken from the originating
  authors' repository.
  NOTE (not citable): tier: data provenance, read from the methods and checked
  against the reference list. Recorded because the chapter's standing problem
  in this block is counting analyses as measurements: these are two reanalyses
  of other groups' material, which makes the analysis independent of the data
  producers and makes the two cohorts not independent of the studies they came
  from. The long-read cohort is reference 60, Ren and colleagues 2023, and the
  short-read cohort reference 59, Greenwald and colleagues 2024, both listed
  with their bylines at L363 and L362; neither byline overlaps the Su et al.
  author list, which is what makes the independence statement checkable rather
  than assumed. The methods say 13 samples were obtained for the long-read
  cohort while the results at L63 report 11 analysed, and the lines read do
  not say which two were dropped. The lines read are a preprint. Same paper as
  SCS-022, SCS-023, SCS-242, SCS-346 and SCS-353.

[SCS-355] @jiang2025spatialapa (2025) full_text conf=high PREPRINT
  CLAIM: In a spatially resolved polyadenylation atlas of human tissue, TSPAN8
  was expressed specifically in the cancer-epithelial-enriched spots of
  triple-negative breast cancer and used a subtype-specific poly(A) site at
  one chromosome 12 locus there, and single-cell transcriptomic analysis of
  the same tumour type reproduced the finding and identified TSPAN8 as the
  marker of a distinct cancer-epithelial subpopulation.
  NOTE (not citable): tier: a named gene, a spatially resolved 3-prime isoform
  measurement, and confirmation of the same event in a second assay on the
  same tumour type. This is the document the chapter's leads describe and the
  research pass did not record, and it is the second human tumour case among
  the chapter's sources, independent of SCS-353. Scope: the tumour subtype is
  one of four compared, the cancer-epithelial identity of a spot is itself a
  gene-level deconvolution output as SCS-359 records, and the second assay is
  single-cell transcriptomics of the same tumour type rather than an
  orthogonal chemistry on the same section. The lines read are a preprint.
  Same paper as SCS-201, SCS-356 and SCS-359.

[SCS-356] @jiang2025spatialapa (2025) full_text conf=high PREPRINT
  CLAIM: That atlas was assembled from 363 spatial transcriptomic datasets
  drawn from 56 projects, covering 18 human tissues and 76 disease states, and
  it holds 346,932 polyadenylation events across 52,175 genes, counted over a
  collection that mixes healthy with diseased tissue.
  NOTE (not citable): tier: scope of a resource, read from the paper's own
  summary. Promoted out of a lead because the counts are large enough to be
  quoted and a lead cannot be cited. Three constraints on quoting them. The
  gene denominator must be printed as the authors print it, 52,175 genes, and
  not glossed as protein-coding, because it exceeds the annotated human
  protein-coding gene count and so includes non-coding genes; the lines read
  do not state the inclusion rule, so the chapter should not supply one. The
  figure is an event count over a mixed health-and-disease collection, not a
  per-tissue or per-healthy-tissue count. And the statement that
  polyadenylation showed stronger organ specificity than gene expression,
  which the chapter's lead attributes to this paper, is at L56 in the
  discussion and is not claimed here; it would need its own record anchored on
  the results before the chapter used it. The lines read are a preprint and
  the figures should be re-checked against a published version. Same paper as
  SCS-201, SCS-355 and SCS-359.

[SCS-357] @cohen2025whole (2026) full_text conf=high PREPRINT
  CLAIM: In the imaging study the cell-type identity of each segmented cell is
  also a model's output. Class and subclass annotations were carried onto the
  imaged cells from an Allen Institute single-cell RNA-seq reference through
  canonical-correlation integration over genes that were highly variable in
  either dataset, each imaged cell taking whichever label was commonest among
  its hundred nearest reference neighbours, with that label's share reported
  as a confidence score.
  NOTE (not citable): tier: description of the attribution procedure, from the
  methods. Recorded because the chapter's sentence that every cell-type
  attribution in its spatial results passes through a gene-level model had no
  record behind it for the imaging results, and this is that record: the
  integration and the anchors run on highly variable genes, not on isoforms,
  even though the measurement itself is isoform-resolved. Two things the
  chapter must keep straight. Label transfer onto a segmented cell is not
  deconvolution of a mixed spot into proportions, so the two should not be
  named with one word; and the reference was filtered to the brain regions the
  imaging covered, which is a scope on the label set rather than a validation
  of it. The lines read are a preprint. Same paper as SCS-020, SCS-021 and
  SCS-231 to SCS-234.

[SCS-358] @sangaram2024spotless (2024) full_text conf=medium PREPRINT
  CLAIM: The dedicated benchmark of this method class evaluated 11
  deconvolution methods, eight of them spatial tools, for performance,
  stability and scalability, on 66 synthetic datasets made up of 63 silver and
  three gold standards plus two application datasets, against a
  random-proportion null and a non-negative-least-squares baseline, with each
  method's own authors consulted on how to run it.
  NOTE (not citable): tier: method comparison on synthetic and application
  datasets. The authors' own independence of the 11 methods was not checked
  and is not asserted here. This is the bound the chapter's negative needs.
  The eight spatial tools the cited line names, cell2location, DestVI, DSTG,
  RCTD, SpatialDWLS, SPOTlight, stereoscope and STRIDE, include both of the
  tools this chapter's own sources use, and nothing in the lines read
  evaluates any of them on isoform- or transcript-level input: the quantity
  predicted throughout is a cell-type proportion. That supports the scoped
  statement that the method class has been benchmarked only on gene
  measurements, which is what the chapter may say; it does not support an
  unscoped claim that no isoform-level test exists anywhere. The composition
  of the standards and the scoring metrics are set out in the figure legend at
  L18 and in the abstract rather than in the body line cited here, so they are
  not claimed. The lines read are the bioRxiv preprint; source.doi carries the
  published eLife version, whose journal, year and DOI came from the corpus
  search listing for this document and not from its meta.json. New bibkey:
  this document was not previously cited in the book.

[SCS-359] @jiang2025spatialapa (2025) full_text conf=high PREPRINT
  CLAIM: In that polyadenylation atlas the cell-type identity attached to a
  spot is a deconvolution output, not a measurement: the authors state that
  integrating single-cell RNA-seq data is what allows spot deconvolution and
  the assignment of polyadenylation events to cell types, so the
  cancer-epithelial-enriched spots of its breast cancer result are a
  gene-level model's labels.
  NOTE (not citable): tier: description of the attribution procedure, taken
  from the authors' discussion of their own framework. It is the third
  instance in this chapter's sources of an isoform-level or 3-prime-level
  signal given a cell type by a gene-level model, after SCS-230 and SCS-360,
  and it is what the cancer-epithelial-enriched spots in SCS-355 rest on. The
  deconvolution tool is not named in the lines read; SPOTlight appears in the
  reference list at L131 and the methods line that would name the tool was not
  located. The same line also carries the authors' own statement that 10x
  Visium resolution and sensitivity limit polyadenylation detection in
  heterogeneous or sparse tissue, which bounds the atlas the way SCS-222
  bounds the chapter's other spot-based results. The lines read are a
  preprint. Same paper as SCS-201, SCS-355 and SCS-356.

[SCS-360] @lebrigand2023spatial (2023) full_text conf=high
  CLAIM: In the Visium-plus-Nanopore study that produced two of the sections
  this chapter reanalyses, an isoform's cell-type origin was inferred rather
  than observed: spots were deconvoluted with a reference-based gene-level
  tool against an external single-cell dataset, cell types contributing at
  least 8 per cent of a spot were kept, and those gene-level deconvolution
  scores were then correlated across spots with the expression of the gene's
  individual isoforms.
  NOTE (not citable): tier: description of the attribution procedure, taken
  from the methods. This is the closed-set result the chapter's negative needs
  on its own sources: the route from a spot's isoform counts to a cell type
  runs through a gene-level deconvolution score, exactly as at SCS-230, and
  the same procedure was applied to the olfactory bulb section and to the two
  coronal sections, which are the sections reanalysed at SCS-022, SCS-346 and
  SCS-353. The correlation is across spots and per gene, so it supports a
  statement about which cell type an isoform tends to accompany and not about
  which cell type contains it. Same paper as SCS-221, whose note records that
  this laboratory also produced the material behind SCS-010 and SCS-296 and
  overlaps the imaging group of SCS-235 to SCS-237 and SCS-259.
