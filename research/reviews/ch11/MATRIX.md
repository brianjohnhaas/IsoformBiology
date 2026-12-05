# Chapter 11: cross-block author, affiliation and input-data matrix

Pass whose only job is relationships across all 316 records of
`research/11-transcript-to-protein.yml` at once, because the seven id-block
reviewers cannot see a relationship whose two sides sit in different blocks.
Read-only on the repository; nothing in the research file was changed.

## Definitions used for the headline counts

The 316 records cite **80 distinct `doc_id`s**. Every record of a given
`doc_id` carries an identical `source.authors` string, so there is one author
list per document and no within-document metadata conflict (the twelve
duplicated entries another chapter had do not recur here).

Two matrices were computed.

1. **Metadata matrix.** Pairwise intersection of the records' own
   `source.authors` fields, matched on surname plus first initial after
   stripping accents. **66 document pairs** share at least one name.
2. **Byline-first matrix.** The same computation after replacing each
   document's author list with the byline actually read from the document,
   where the document has one. **65 document pairs** share at least one name.

**The headline count is 65**, and it is the byline-first one, because three
metadata pairs are contradicted by the document and two real pairs are
invisible in the metadata (next section). Of the 65:

| | pairs |
|---|---|
| both sides' bylines read | 30 |
| one side's byline read, other side metadata only | 26 |
| neither side has a byline (metadata only) | 9 |

**53 of the 80 documents carry a byline line**; the other 27 do not. 25 are
abstract-only records whose body is a single line `L1` with no byline, no
affiliation block and no reference list (every numeric `doc_id` in the file);
2 are the `source_type: proteins` UniProt entries `P62847` and `P62849`, whose
`authors` field is the string "UniProt Consortium", a curation body and not a
person. Three further documents are full text but print no byline anywhere in
`content.lines`: `bio_c9befc916cc2`, `bio_0f3300f277ba`, `bio_553e5edce278`.
For all 27, the author list rests on the Crossref-resolved metadata field
alone, which is the publisher's deposited record and not a line I read.

**Reads.** Lines 1-12 of all 78 paper documents and 1-6 of the two protein
entries were dumped once to a file each and read from there, never truncated;
a further nine documents were grepped whole for specific names, references and
accessions. The dumps are in the pass's scratch subdirectory.

## The metadata field and the byline disagree on five documents

This matters more than the pair count, because an overlap recorded in
`source.authors` is not the same evidence as a name printed on a byline.

| doc_id | metadata names | byline names | what differs |
|---|---|---|---|
| `bio_dd6f4fc16e2a` | 64 | 43 | 21 metadata names are absent from the byline read at L2 |
| `PMC11014633` | 38 | 34 | 5 metadata names absent from byline L3; Devlin M. Campbell on the byline is absent from the metadata |
| `bio_ea2f2a326e66` | 23 | 15 | 8 metadata names absent from byline L2 |
| `PMC8563012` | 12 + "Tabula Sapiens Consortium" | 162 | the metadata contracts the consortium roster to a token; 152 byline names are not in the field |
| `bio_68a8e7ff6c37` | 24 | 24 | agrees; listed because it is the control that shows the others are not a parsing artefact |

The first three are all `preprint: true` records whose `source.doi` is the
journal version's, so Crossref returned the journal author list while the text
read was the preprint's. **Three overlaps therefore exist only in the metadata
and are contradicted by the document:**

- `PMC7397870` / `bio_dd6f4fc16e2a` on **Baranov, P. V.** The preprint names
  him only in its acknowledgements: `bio_dd6f4fc16e2a` L299, "We are grateful
  to Prof. Pavel Baranov of the University College Cork for suggestions and
  critical comments during the preparation of this manuscript." He is not on
  byline L2. He *is* on the byline of `PMC13010147` L3, so that pair stands.
- `18635717` / `bio_dd6f4fc16e2a` on **Kellis, M.** In the preprint, Kellis
  appears at L251 and L296 in the reference list and at L313 as a developer of
  a tool used, "developed by I. Jungreis, M. Lin and M. Kellis at the Broad
  Institute (manuscript in preparation)". Not on byline L2.
- `PMC12976096` / `bio_dd6f4fc16e2a` on **Wang, L. C. / Wang, L.** The
  metadata-only name is absent from byline L2, and the two forms differ in the
  middle initial in any case.

And **two pairs exist only once the bylines are read**, both through the
Tabula Sapiens roster that `PMC8563012`'s metadata field hides: `18635717` /
`PMC8563012` and `PMC6158760` / `PMC8563012`. Both are weak (below).

## Full pair table

65 document pairs sharing at least one name, byline-first. "both bylines" means
I opened a byline on each side and found the name on both. Declaration status
is defined in the section after the ranked findings.

| doc A | doc B | n | shared names (A form / B form) | evidence | declared |
|---|---|---|---|---|---|
| PMC13010147 | bio_dd6f4fc16e2a | 33 | M Mar Alba; Julie L Aspden; Ariel Alejandro Bazzini / Ariel A Bazzini; Elspeth A Bruford; Marie A Brunet; Anne-Ruxandra Carvunis; Sonia Chothani; Jyoti Sharma Choudhary / Jyoti Choudhary; Jim Clauwaert; Kellie Dean; Eric W Deutsch; Pouya Faridi; Ivo Fierro-Monti; Adam Frankish; Norbert Hubner; Leron W Kok; Thomas F Martinez; Gerben Menschaert; Robert L Moritz; Jonathan Mudge / Jonathan M Mudge; Sandra Orchard; John R Prensner; Owen J L Rackham / Owen Rackham; Xavier Roucou; Jorge Ruiz-Orera; Sarah Slavoff / Sarah A Slavoff; Nicola Ternette; Eivind Valen; Sebastiaan van Heesch; Juan Antonio Vizcaino; Aaron Wacholder; Wei Wu; Zhi Xie | both bylines | declared one side (PRO-185) |
| 186119947 | bio_ea2f2a326e66 | 15 | Hallbeck, M. / Martin Hallbeck; Heneka, M. T. / Michael T. Heneka; Ingelsson, M. / Martin Ingelsson; Jackson, W. S. / Walker S. Jackson; Jonson, M. / Maria Jonson; Kaczmarczyk, L. / Lech Kaczmarczyk; Lucena, P. B. / Pablo B. Lucena; Magadi, S. S. / Srivathsa S Magadi; Maqdissi, J. A. / Joseph Agi Maqdissi; Paul, G. / Gesine Paul; Perkins, M. / Matthew Perkins; Petzold, G. C. / Gabor C. Petzold; Reichenbach, N. / Nicole Reichenbach; Watts, J. C. / Joel C. Watts; Zijlstra, J. J. / Jente J. Zijlstra | one byline | declared one side (PRO-282) |
| 18635717 | bio_68a8e7ff6c37 | 10 | Aguet, F. / Francois Aguet; Ardlie, K. G. / Kristin Ardlie; Hoffman, P. J. / Paul Hoffman; Jian, R. / Ruiqi Jian; Jiang, L. / Lihua Jiang; Lappalainen, T. / Tuuli Lappalainen; MacArthur, D. G. / Daniel G MacArthur; Mohammadi, P. / Pejman Mohammadi; Snyder, M. P. / Michael Snyder; Tang, H. / Hua Tang | one byline | silent |
| 155221195 | bio_0dd5ca6372bc | 8 | Brumwell, A. / Andrea Brumwell; Fell, L. / Leslie Fell; Goodbrand, J. / Jenna Goodbrand; Kerry, J. / Jenna Kerry; Mizzoni, M. / Morgan Mizzoni; Rosen, M. N. / Michael N. Rosen; Specker, E. J. / Erin J. Specker; Uniacke, J. / James Uniacke | one byline | declared one side (PRO-281) |
| 62346183 | PMC11014633 | 7 | Balcha, D. / Dawit Balcha; Calderwood, M. A. / Michael A. Calderwood; Hao, T. / Tong Hao; Hill, D. E. / David E. Hill; Sahni, N. / Nidhi Sahni; Sheynkman, G. M. / Gloria Sheynkman; Vidal, M. / Marc Vidal | one byline | cross-referenced, relation unstated (PRO-103,PRO-109) |
| PMC12207440 | PMC12686416 | 4 | Yeun-Jun Chung; Dahye Nam; Jiyeon Park; Bin Tian | both bylines | declared one side (PRO-285) |
| 155221195 | PMC7025504 | 3 | Brumwell, A. / Andrea Brumwell; Fell, L. / Leslie Fell; Uniacke, J. / James Uniacke | one byline | declared one side (PRO-288,PRO-302,PRO-307,PRO-317) |
| PMC11162997 | PMC12207440 | 3 | Yeun-Jun Chung; Da Hae Nam / Dahye Nam; Jiyeon Park | both bylines | silent |
| PMC11162997 | PMC12686416 | 3 | Yeun-Jun Chung; Da Hae Nam / Dahye Nam; Jiyeon Park | both bylines | declared one side (PRO-285) |
| PMC12047184 | PMC8892804 | 3 | Peter J. Castaldi; Ben Jordan / Ben T. Jordan; Gloria M. Sheynkman | both bylines | declared one side (PRO-386) |
| PMC7025504 | bio_0dd5ca6372bc | 3 | Andrea Brumwell; Leslie Fell; James Uniacke | both bylines | declared one side (PRO-288,PRO-302,PRO-307,PRO-317) |
| 1000508174 | 155221195 | 2 | Goodbrand, J.; Uniacke, J. | metadata only | declared one side (PRO-308) |
| 1000508174 | bio_0dd5ca6372bc | 2 | Goodbrand, J. / Jenna Goodbrand; Uniacke, J. / James Uniacke | one byline | declared one side (PRO-308) |
| 103387344 | PMC3045584 | 2 | Kalmar, L. / Lajos Kalmar; Tompa, P. / Peter Tompa | one byline | silent |
| 119260823 | 55651774 | 2 | Tress, M. L.; Valencia, A. | metadata only | silent |
| 119260823 | 67740653 | 2 | Tress, M. L.; Valencia, A. | metadata only | declared one side (PRO-385) |
| 119260823 | PMC13010147 | 2 | Frankish, A. / Adam Frankish; Orchard, S. / Sandra Orchard | one byline | silent |
| 119260823 | bio_dd6f4fc16e2a | 2 | Frankish, A. / Adam Frankish; Orchard, S. / Sandra Orchard | one byline | silent |
| 177026896 | PMC13010147 | 2 | Chothani, S. P. / Sonia Chothani; Rackham, O. J. / Owen J L Rackham | one byline | silent |
| 177026896 | bio_dd6f4fc16e2a | 2 | Chothani, S. P. / Sonia Chothani; Rackham, O. J. / Owen Rackham | one byline | cross-referenced, relation unstated (PRO-189) |
| 18635717 | PMC8563012 | 2 | Huang, K. H. / Kerwyn Casey Huang; Li, Q. / Qiqing Li | one byline | silent |
| 38825505 | PMC13010147 | 2 | Gerstein, M. B. / Mark Gerstein; Rozowsky, J. S. / Joel Rozowsky | one byline | silent |
| 54701898 | PMC10713452 | 2 | Blencowe, B. J. / Benjamin J. Blencowe; Weatheritt, R. J. / Robert J. Weatheritt | one byline | declared both sides (PRO-214,PRO-215) |
| 55651774 | 67740653 | 2 | Tress, M. L.; Valencia, A. | metadata only | declared one side (PRO-219) |
| 61477312 | PMC4764583 | 2 | Doudna, J. A. / Jennifer A Doudna; Floor, S. N. / Stephen N Floor | one byline | silent |
| 62346183 | PMC5591010 | 2 | Vidal, M. / Marc Vidal; Xia, Y. / Yu Xia | one byline | declared both sides (PRO-101,PRO-122) |
| PMC10721188 | PMC13010147 | 2 | Anne-Ruxandra Carvunis; Aaron Wacholder | both bylines | silent |
| PMC10721188 | bio_dd6f4fc16e2a | 2 | Anne-Ruxandra Carvunis; Aaron Wacholder | both bylines | declared one side (PRO-193) |
| PMC11014633 | PMC5591010 | 2 | Luke Lambourne; Marc Vidal | both bylines | declared both sides (PRO-148,PRO-116,PRO-117,PRO-118) |
| PMC13010147 | PMC7156646 | 2 | M Mar Alba / M. Mar Alba; Jorge Ruiz-Orera | both bylines | silent |
| PMC4298651 | bio_dd6f4fc16e2a | 2 | Maria J Martin / Maria Jesus Martin; Juan Antonio Vizcaino | both bylines | silent |
| PMC7156646 | bio_dd6f4fc16e2a | 2 | M. Mar Alba / M Mar Alba; Jorge Ruiz-Orera | both bylines | silent |
| bio_68c4bad06c08 | bio_dd6f4fc16e2a | 2 | Lorenzo Calviello; Uwe Ohler | both bylines | silent |
| 1000508174 | PMC7025504 | 1 | Uniacke, J. / James Uniacke | one byline | declared one side (PRO-317) |
| 103512582 | 18635717 | 1 | Roe, B. A. / Roe, B. | metadata only | silent |
| 119260823 | 18635717 | 1 | Guigo, R. / Guigó, R. | metadata only | silent |
| 119260823 | PMC11014633 | 1 | Frankish, A. / Adam Frankish | one byline | silent |
| 119260823 | PMC3045584 | 1 | Hegyi, H. / Hedi Hegyi | one byline | silent |
| 177026896 | 18635717 | 1 | Lee, C. Q. / Lee, C. M. | metadata only | silent |
| 18635717 | PMC11014633 | 1 | Li, G. / Guangyuan Li | one byline | silent |
| 18635717 | PMC13010147 | 1 | Kellis, M. / Manolis Kellis | one byline | silent |
| 18635717 | bio_7cb3e4f0b587 | 1 | Nguyen, D. Y. / Nguyen, D. | metadata only | silent |
| 29785618 | bio_dd6f4fc16e2a | 1 | Ingolia, N. T. / Nicholas T Ingolia | one byline | silent |
| 33834255 | PMC4697748 | 1 | Mayr, C. / Christine Mayr | one byline | declared one side (PRO-279) |
| 33834255 | PMC8137139 | 1 | Mayr, C. / Christine Mayr | one byline | silent |
| 38825505 | PMC4299517 | 1 | Zhang, J. / Jiajing Zhang | one byline | silent |
| 62346183 | PMC12047184 | 1 | Sheynkman, G. M. / Gloria M. Sheynkman | one byline | silent |
| 62346183 | PMC8892804 | 1 | Sheynkman, G. M. / Gloria M. Sheynkman | one byline | silent |
| P62847 | P62849 | 1 | UniProt Consortium | metadata only | silent |
| PMC11014633 | PMC12047184 | 1 | Gloria Sheynkman / Gloria M. Sheynkman | both bylines | silent |
| PMC11014633 | PMC13010147 | 1 | Adam Frankish | both bylines | silent |
| PMC11014633 | PMC8892804 | 1 | Gloria Sheynkman / Gloria M. Sheynkman | both bylines | silent |
| PMC11014633 | bio_dd6f4fc16e2a | 1 | Adam Frankish | both bylines | silent |
| PMC11155197 | PMC13010147 | 1 | Thomas F Martinez | both bylines | silent |
| PMC11155197 | bio_dd6f4fc16e2a | 1 | Thomas F Martinez | both bylines | silent |
| PMC12207440 | PMC5995920 | 1 | Bin Tian | both bylines | silent |
| PMC12686416 | PMC5995920 | 1 | Bin Tian | both bylines | silent |
| PMC13010147 | PMC4298651 | 1 | Juan Antonio Vizcaino | both bylines | silent |
| PMC13010147 | PMC7397870 | 1 | Pavel V Baranov / Pavel V. Baranov | both bylines | silent |
| PMC13136898 | PMC6961840 | 1 | Ruben Shrestha / Rajani Shrestha | both bylines | silent |
| PMC3250501 | PMC3847777 | 1 | Christopher B. Burge | both bylines | silent |
| PMC4697748 | PMC8137139 | 1 | Christine Mayr | both bylines | silent |
| PMC4965872 | PMC5836368 | 1 | Xi Wang / Xiaojing Wang | both bylines | silent |
| PMC4965872 | PMC7392665 | 1 | Wei Chen | both bylines | silent |
| PMC6158760 | PMC8563012 | 1 | Meeyeon Park / Madeline Park | both bylines | silent |

One further pair, `PMC4299517` / `PMC8563012`, is excluded: it came only from a
surname-token heuristic matching "Alexander J Diaz de Arce" against "Antoine de
Morree" on the particle "de". It is not an overlap.

## Ranked findings: what follows from the overlap

Ranked by consequence, not by the size of the intersection. A pair that shares
names and bears on nothing is a line in the table above and not a finding.

### 1. A record's own claim sentence calls a paper "independent" of a paper with which it shares both senior authors

`119260823` (ENCODE pilot protein complement, 2007), `67740653` (most highly
expressed genes have a single dominant isoform, 2015) and `55651774` (a 2017
review, "Alternative splicing may not be the key to proteome complexity") all
carry **Tress, M. L.** and **Valencia, A.** in `source.authors`. The chapter
cites all three, at PRO-385/PRO-158, PRO-352/PRO-218 and PRO-219.

PRO-385's **claim sentence** opens "An earlier and independent examination of
annotated alternative isoforms...", and its note calls it "the dissenting
independent voice" and "the opposite pole from PRO-352". PRO-352 is
`67740653`. The two are not opposite poles held by different parties: the same
two people are on both author lists, and on the 2017 review that states the
sceptical case a third time. So the chapter's sceptical pole, read as three
sources, is one group's position restated across a decade.

`research/reviews/notes-ch11.md` raised exactly this under "A possible shared
laboratory the chapter must not assume away" and recorded it as unresolvable:
"Both are abstract-only with no author list, one's authors appear in corpus
reference lists, and the other's could not be established at all." That was
true of `meta.json`. It is no longer true of the records, because
`resolve_metadata.py` has since filled all three `authors` fields from
Crossref, and they agree. PRO-219's note still says "whether these are the same
authors as PRO-218 was not established from anything read", which is stale
against the field in its own record block.

**Evidence tier: metadata only, on all three documents.** All three are
abstract-only: `119260823`, `67740653` and `55651774` each hold one line L1
which is the abstract, with no byline, so there is no byline on which to
confirm this and there will not be one in this corpus. The three fields are
mutually consistent and were resolved by the same authoritative route, which is
the strongest evidence available here, and it is not a byline. The relationship
should be stated in the book's own voice as a shared-authorship relation taken
from bibliographic metadata, and the word "independent" should come out of
PRO-385's claim sentence either way: a claim that asserts independence needs
evidence of independence, and there is none here.

### 2. Two interaction results the chapter weighs against each other share seven authors including the earlier paper's last author

`62346183` (Yang et al., widespread expansion of interaction capabilities, 2016;
PRO-101 to PRO-103) and `PMC11014633` (Lambourne et al., TF isoform
properties; PRO-105 to PRO-149) share **Vidal, M.** (last author of the 2016
paper), **Hill, D. E.**, **Calderwood, M. A.**, **Hao, T.**, **Balcha, D.**,
**Sahni, N.** and **Sheynkman, G.** The `PMC11014633` side is byline-verified
at L3 and its affiliation block L4 is "Center for Cancer Systems Biology
(CCSB), Dana-Farber Cancer Institute". The `62346183` side is abstract-only, so
that half rests on the metadata field.

This is exactly the configuration the records set up as a disagreement. PRO-103
records the 2016 authors' reading that "alternative isoforms sit in an
interaction network like separate proteins", and its note says it is recorded
separately "because PRO-110 and PRO-111 report a later experiment whose
directly comparable measurement partly disagrees with this reading". PRO-109's
note says "it points the other way from PRO-103". Neither side says the two
experiments come from a heavily overlapping group at the same centre. Nor does
any record say it about the corroborating direction, which is the sharper half:
PRO-102 (most isoform pairs share fewer than half their partners, 2016) and
PRO-111/PRO-113 (two-thirds differ in at least one activity; 91 per cent differ
in at least one property, 2025) are the two results most likely to be set side
by side as the quantitative case that isoforms differ, and they are not two
independent measurements of it.

The pair is classified "cross-referenced, relation unstated": PRO-103 and
PRO-109 point at each other and neither states the overlap. By contrast the
*adjacent* relationships are declared — PRO-116 declares Lambourne and Vidal
shared between `PMC5591010` and `PMC11014633`, and PRO-122 says the agreement
there is "between two largely non-overlapping gene sets analysed by partly
overlapping author groups". The one pair with seven shared names is the one
left silent.

### 3. A reference catalogue is built partly from a study the chapter cites separately as its independent cross-check, by the same first author

`PMC13010147` (expanded reference catalog of translated ncORFs, PRO-185) states
at L95 that it took "seven distinct Ribo-seq ncORF datasets" from the first
catalog "plus two new Ribo-seq ncORF datasets that were published in 2022 [12]
and 2023 [11]", and at L96 that ncORFs were collected "from nine studies
[4-12]". Reference [12] is the human body map translation project, which L92
describes as "ncORFs from the human body map translation project, extending the
coverage of our resource to 11 additional primary human tissues and cell types
[12]". That is `177026896` (PRO-184), whose own claim gives "six primary human
cell types and five tissues", which is those 11.

`177026896` also shares **Chothani, S. P. / Sonia Chothani** and **Rackham, O.
J. / Owen J L Rackham** with `PMC13010147`, where Chothani is first author of
both. `PMC13010147`'s byline is verified at L3 (48 of 48 metadata names
present); `177026896` is abstract-only, so its half is metadata only, and the
name forms differ by a middle initial on both names.

Consequence. PRO-184's note says "The 603 of 7,767 is measured against
independent datasets rather than matched samples, so it is agreement between
two assays and not a replication." The phrase is about assays and is fine as
written, but the chapter now holds PRO-184 as a footprint-first count and
PRO-185 to PRO-192 as the peptide-first assessment of a catalogue that
*contains* PRO-184's own call set, built by PRO-184's own first author. PRO-189
is the sharpest case: an 88.7 per cent footprint-support rate for frames with
two peptides, where the footprint evidence being checked against is in part the
same project's. PRO-185's note does say "this paper shares many authors with
those, so they are not independent of each other", which covers
`PMC13010147` against `bio_dd6f4fc16e2a`. It does not cover either of them
against `177026896`, and nothing anywhere records that the catalogue pools
PRO-184's dataset.

### 4. A long-read validation uses as its truth set a dataset produced by four of its own authors, and the document says so

`bio_68a8e7ff6c37` (GTEx long-read transcriptome, PRO-170) validates its novel
transcripts against mass spectrometry. Its L33 reads "We validated our novel
transcripts via proteome mass spectrometry data of 32 GTEx samples 32", and
reference 32 at L98 is "Jiang, L. et al. A Quantitative Proteome Map of the
Human Body. Cell 183, 269-283.e19 (2020)". That is `18635717`, which the
chapter cites separately as PRO-357.

Its author-contribution statement at L62 reads "LJ, RJ, HT and MS provided and
analyzed the data for the proteomic validation". Byline L2 of
`bio_68a8e7ff6c37` carries Lihua Jiang, Ruiqi Jian, Hua Tang and Michael
Snyder, i.e. the first and last authors of `18635717` and two others. The two
documents share ten names in all; `bio_68a8e7ff6c37`'s byline is verified
(24 of 24), `18635717` is abstract-only with a 174-name roster, so that side is
metadata only — but the authorship link here does not depend on the roster,
because one document's own byline and its own reference entry establish it.

Consequence. PRO-170 is the chapter's peptide-level check on long-read
transcript models. Its note scopes the sample relationship carefully — "The
proteomics samples are GTEx samples rather than the same material as the long
reads" — and says nothing about who produced them. A validation whose
validating dataset was produced and analysed by four of the validating paper's
own authors is not a cross-assay check by an outside party, and PRO-170 and
PRO-357 must not be presented as two independent lines on GTEx material.
Undeclared on both sides.

### 5. A five-tool benchmark's own group is a prior user of one of the five, and the benchmark's input data is that group's own

`PMC11155197` (Tong, Hah, Martinez; PRO-178 to PRO-182) benchmarks RibORF
v0.1, RibORF v1.0, Ribo-TISH, RiboCode and ORFquant. PRO-178's note says it is
a "benchmark of five named tools on one shared dataset by a group that authored
none of the five". That is literally true and I confirmed it at the reference list: none of the three
byline names at L3 appears in the reference entries for the five tools, which
are L106 (RibORF v0.1, Ji Z, Song R, Regev A et al.), L116 (RibORF v1.0, Ji Z),
L117 (Ribo-TISH, Zhang P et al.), L118 (RiboCode, Xiao Z et al.) and L119
(ORFquant, Calviello L, Hirsekorn A, Ohler U). Two things the record does not say, both stated by the paper:

- L22: "RibORFv0.1 is the oldest tool of those we compared and **is the tool we
  have used to annotate microprotein-coding smORFs in our previous studies**
  [12, 19]." References [12] and [19] are Martinez TF et al., Nat Chem Biol
  2020 and Martinez TF et al., Cell Metab 2023 — the benchmarking paper's own
  last author.
- L44: the paired-end RNA-seq used in the benchmark was "originally generated
  in Martinez et al. [12]", the same paper.

So the comparison is run on the referee's own data, over a tool set that
includes the referee's own working tool, and the records carry neither fact.
PRO-179 and PRO-180 are the records most exposed, because they report which
tools degrade on lower-quality data and by how much.

The same reference list also shows this document citing `177026896` at L111,
which is a chapter 11 source (PRO-184), and at L110 the
Mudge/Ruiz-Orera/Prensner standardisation paper that the ncORF consortium line
descends from, which this chapter does not hold as a document.

Separately, one of the five compared tools is itself a document the chapter
cites: ORFquant is `bio_68c4bad06c08` (PRO-177), and PRO-174 and PRO-177 are
the ORQAS-versus-ORFquant pair. Nothing records that the benchmark judging
ORFquant and ORFquant's own paper are both chapter sources. ORFquant's authors
Calviello and Ohler are co-authors of Martinez on `bio_dd6f4fc16e2a` (both
bylines read), which is a 41-name consortium byline and therefore weak on its
own; it is listed in the table and is not the finding.

### 6. The same work is recorded under two `doc_id`s three times; one of the three is undeclared on both sides

Three `doc_id` pairs are one work each, sharing a DOI and a bibkey:

| pair | bibkey | declared |
|---|---|---|
| `155221195` / `bio_0dd5ca6372bc` | kerry2024rps24hypoxia | yes, PRO-281 ("This is the same work as PRO-048 to PRO-051") |
| `186119947` / `bio_ea2f2a326e66` | magadi2025rps24 | yes, PRO-282, with an action for the orchestrator |
| `61477312` / `PMC4764583` | floor2016tripseq | **no** |

`61477312` is the bioRxiv abstract of the eLife paper held in full at
`PMC4764583`. PRO-354 (on `61477312`) says it read the preprint abstract and
that the recorded DOI is the journal version's, but it does not say that
PRO-248 to PRO-252 are records of the same paper's full text, and none of those
five mentions PRO-354. A reviewer meeting PRO-354 and PRO-251 separately has no
way to tell that the hundred-fold reporter range and the isoform-restricted
reporter results come from one paper, and the shared bibkey means no gate will
raise it. Not a false independence yet, but the configuration that produces
one.

### 7. The hypoxia RPS24 strand and the Chung RPS24 strand: declared, but one pair of each is silent and the Chung pair also shares a data download

Both clusters are well declared overall and both have one silent pair.

**Uniacke (Guelph).** `PMC7025504`, `bio_0dd5ca6372bc` / `155221195` and
`1000508174` form a four-document single-laboratory cluster on RPS24 and
hypoxia. James Uniacke is on all four author lists, on the bylines of the two
that have one. The notes declare it repeatedly and well: PRO-288, PRO-302
("the last author is shared, so the chapter must not present the two as two
groups raising the same idea"), PRO-307, PRO-308 ("NOT independent of
kerry2024rps24hypoxia"), PRO-317 ("all three hypoxia records share a source
laboratory"), and notes-ch11.md states "The entire hypoxia strand is one
laboratory". Nothing undeclared here; this is the standard the rest of the file
should meet.

**Chung (Catholic University of Korea).** `PMC11162997`, `PMC12207440` and
`PMC12686416` share Yeun-Jun Chung, Jiyeon Park and Nam (Da Hae Nam / Dahye
Nam) on all three bylines, plus Bin Tian on two. PRO-285 declares it squarely:
"Shares a laboratory with park2024rps24 and nam2025rps24kras: four of the five
authors recur, so this is not an independent confirmation of those papers."
The affiliation blocks support it (all three name the Precision Medicine
Research Center or Department of Microbiology, College of Medicine, The
Catholic University of Korea). But the `PMC11162997` / `PMC12207440` pair
itself is silent, and the shared-data relation is recorded nowhere:
`PMC12207440` L35 and `PMC12686416` both cite **PRJNA523380**, the CCLE
RNA-seq deposit in the SRA, as their source of cell-line data. PRO-287's
denominator is "fifty-one breast cancer cell lines from the Cancer Cell Line
Encyclopedia". So the two papers' cell-line counts are two analyses of one
download by one group, not two samplings, and no record says so.

### 8. Christine Mayr's laboratory supplies both a positive 3'UTR result and the methodological negative that undercuts reporter-based 3'UTR work

`PMC4697748` (Berkovits & Mayr, CD47 UDPL; PRO-274 to PRO-278), `33834255`
(Lee & Mayr, BIRC3; PRO-279) and `PMC8137139` (Mitschka & Mayr, p53 3'UTR;
PRO-262 to PRO-264) all carry Mayr. The first and third are byline-verified
("Christine Mayr" on both) and both affiliation blocks name the Cancer Biology
and Genetics Program, Memorial Sloan Kettering Cancer Center; `33834255` is
abstract-only, so that side is metadata.

PRO-279 declares the `33834255` / `PMC4697748` link cleanly ("Same laboratory
as berkovits2015udpl, so it extends rather than replicates PRO-274"). The
`PMC8137139` relation is declared nowhere. PRO-262 calls it "the strongest
available explanation for why reporter measurements and endogenous measurements
of tail function disagree". That reads as an outside corrective on the reporter
literature, and it is from the laboratory that produced two of the chapter's
reporter-supported positives. This cuts both ways and is not a defect in the
science — a group bounding its own method is a point in its favour — but the
chapter must not present PRO-262 as an external check while citing PRO-274 as a
positive without saying they are one laboratory.

### 9. Lower-consequence overlaps that still bear on a specific sentence

- **`PMC3250501` / `PMC3847777`, Christopher B. Burge, both bylines, both MIT.**
  PRO-376's note says the NAGNAG partition came from "a laboratory unconnected
  with the chapter's partition", and that is correct: the chapter's partition is
  `PMC12047184` (Biosurfer) and there is no overlap with it. But `PMC3250501`
  shares its senior author with `PMC3847777`, the 3'UTR-isoform stability paper
  behind PRO-254 to PRO-258, and nothing records it. Low consequence as the
  records now stand, because the two are cited for unrelated quantities; it
  matters only if a later pass pairs them.
- **`PMC4965872` / `PMC7392665`, Wei Chen, both bylines.** `PMC4965872` L4 and
  `PMC7392665` L5 both name the Berlin Institute for Medical Systems Biology at
  the Max Delbrück Center, with near-identical laboratory names ("Laboratory
  for Functional Genomics and Systems Biology" / "Laboratory for Systems
  Biology and Functional Genomics"). Neither document maps an author to an
  affiliation line, so "the same Wei Chen" is this project's reading of a full
  byline name plus a matching institution, not a statement either document
  makes. No consequence found: PRO-366 travels with PRO-362, not with the
  `PMC4965872` records.
- **`PMC12207440` / `PMC5995920` and `PMC12686416` / `PMC5995920`, Bin Tian.**
  Full given name on all three bylines. `PMC5995920` L4 is Rutgers New Jersey
  Medical School; the two later papers name the Wistar Institute, consistent
  with one person changing institution but not stated by any document. PRO-261
  already declares `PMC5995920` not independent of the chapter's other arsenic
  result; the Chung-paper link is silent and carries nothing, since PRO-261's
  subject is stress-induced APA and the RPS24 records are a different argument.
- **`PMC13010147` / `PMC7156646` and `bio_dd6f4fc16e2a` / `PMC7156646`, M. Mar
  Alba and Jorge Ruiz-Orera, all bylines read.** `PMC7156646` L6 and
  `PMC13010147` L6 both name the Max Delbrück Center. Consequence is modest but
  real in one direction: PRO-164, PRO-166, PRO-168 and PRO-217 declare
  `PMC7156646` as "Same laboratory as PRO-030 to PRO-032", which is the same
  paper and so is a within-paper note, not a cross-document one. The
  cross-document fact — that two of ORQAS's four authors are on both ncORF
  consortium papers the chapter leans on — is undeclared. It bears on PRO-174's
  independence caveat, which is about ORQAS versus ORFquant and not about this.
- **`PMC13010147` / `PMC4298651` and `bio_dd6f4fc16e2a` / `PMC4298651`, Maria
  Jesus Martin and Juan Antonio Vizcaíno, all bylines read**, with EMBL-EBI in
  both affiliation blocks. `PMC4298651` is cited once, at PRO-210, for the
  tryptic search space of UniProt. Both consortium papers concern peptide
  evidence for ncORFs. The overlap is real and byline-confirmed; no sentence in
  the records turns on it.
- **`PMC10721188` / `bio_dd6f4fc16e2a` and `PMC10721188` / `PMC13010147`,
  Carvunis and Wacholder, all bylines read.** The first is declared and
  verified at the byline by PRO-193 itself: "both of this paper's authors appear
  in the author list read at bio_dd6f4fc16e2a L2". I confirm that. The
  `PMC13010147` leg of the same relation is silent and is the same two people,
  so PRO-193's caveat should attach to PRO-185 as well.
- **`119260823` with `PMC13010147`, `bio_dd6f4fc16e2a` and `PMC11014633` on
  Adam Frankish**, and `119260823` with the two consortium papers on Sandra
  Orchard. Mid-list in every case, 46-, 48- and 64-name lists against a 38-name
  one, and nothing in the records turns on them.
- **`PMC12047184`, `PMC8892804`, `PMC11014633` and `62346183` on Gloria
  Sheynkman.** PRO-386 already declares the strongest leg of this and does it
  properly, naming the shared names and the line the byline was read at. The
  `PMC11014633` legs and the `62346183` legs are silent. `PMC12047184` L5 and
  `PMC8892804` L5 both name the Department of Molecular Physiology and
  Biological Physics, University of Virginia.
- **`103387344` / `PMC3045584`, Peter Tompa and Lajos Kalmar**, and
  `119260823` / `PMC3045584` on Hedi Hegyi. The first is a same-group pair on
  the disorder-and-splicing argument, one side abstract-only; the second is one
  mid-list name on a 46-author paper. Silent, and nothing in the records pairs
  these documents.
- **`38825505` / `PMC13010147`, Mark Gerstein and Joel Rozowsky.** Metadata on
  the `38825505` side (abstract-only), byline on the other. Two mid-list names;
  the two documents are cited for unrelated things.
- **`29785618` / `bio_dd6f4fc16e2a`, Nicholas T Ingolia.** `29785618` is the
  APEX-seq paper that notes-ch11.md identifies as load-bearing for the
  entry-channel claim and unreadable here (abstract-only). Its one shared name
  with the consortium preprint carries nothing.

## Shared input data

Computed two ways: a scan of every record's `claim`, `topic` and `note` for
named resources, and an accession grep (`GSE`, `PXD`, `PRJNA`, `PRJEB`, `SRP`,
`E-MTAB`, `phs`, `MSV`, `ERP`, case spelled out) over all 78 paper documents
whole. The 25 abstract-only documents and the two protein entries cannot be
checked this way at all, and that includes `62346183`, `67740653`, `119260823`,
`18635717`, `177026896` and `39616461`, several of which are exactly the
documents where a shared dataset would matter most. Treat every negative below
as "not found in the documents that can be read".

Accessions appearing in more than one document: **two**.

- **PRJNA523380** (CCLE RNA-seq in the SRA) in `PMC12207440` and
  `PMC12686416`. Finding 7 above.
- **GSE72064** (mouse hippocampus ribosome profiling) in `PMC7156646`, which
  downloaded it as one of its input datasets (L52), and in `bio_553e5edce278`,
  which lists it as a data source in its reference list. So ORQAS (PRO-030 to
  PRO-032, PRO-164 to PRO-174, PRO-217) and RiboTxAlign (PRO-183) are two
  isoform-level ribosome-profiling methods partly built on one public dataset,
  with no shared author. **No consequence identified**: PRO-183's reported
  numbers are from simulated footprints with known origin and from mouse brain
  accuracy, and no record sets a RiboTxAlign measurement beside an ORQAS one as
  corroboration. Recorded so that a later pass does not.

Named resources, no accession. These are shared annotation and reference
substrates rather than shared experiments, and they are the reason several
chapter 11 numbers are not independent of each other even where the authors
are:

- **GENCODE** underlies records on eight documents (`PMC11014633`,
  `PMC11155197`, `PMC13010147`, `PMC5591010`, `PMC8892804`, `bio_7cb3e4f0b587`,
  `bio_c9befc916cc2`, `bio_dd6f4fc16e2a`), with the release stated on some and
  not others. PRO-172, PRO-178, PRO-182, PRO-185 and PRO-205 all measure
  against it. This is not an independence defect but it is a common
  denominator, and the SCHEMA's rule about inclusion rules applies: any table
  putting these counts side by side has to name each release.
- **APPRIS** in `67740653`, `bio_7cb3e4f0b587` and `bio_c9befc916cc2`;
  `PMC13010147` also uses APPRIS scores to pick host transcripts (L100). PRO-352
  reports that the dominant protein isoforms "agreed overwhelmingly" with CCDS
  and APPRIS, which it calls "two completely orthogonal sources". That is the
  2015 paper's own characterisation and the note already attributes it to those
  authors; worth flagging that APPRIS is co-developed at the same centre as
  that paper's senior authors, which I could not establish from any document
  held here and have therefore not asserted.
- **HI-II-14 and IntAct** in `PMC5591010` (PRO-116 to PRO-121), already
  declared there, with the two-network discrepancy recorded.
- **3P-seq and 2P-seq data of `PMC3847777`** reused by `PMC4965872`, declared
  by PRO-226 in exactly the right form: "the two studies share a dataset but
  not authors or laboratory", which I confirm at both bylines (Xi Wang, Jingyi
  Hou, Claudia Quedenau, Wei Chen against Noah Spies, Christopher B. Burge,
  David P. Bartel — no overlap).
- **The GTEx proteome of `18635717` reused by `bio_68a8e7ff6c37`**, finding 4.
- **The nine pooled Ribo-seq datasets of `PMC13010147`**, one of which is
  `177026896`, finding 3.
- **UniProt** as the isoform source for `PMC5591010` (declared in PRO-116:
  "the denominators are UniProt isoforms and not GENCODE transcripts"),
  `PMC4298651`, `PMC6961840`, `bio_c9befc916cc2` and the two protein entries.

## Relationships the records already declare

Counting by document pair, over the 65 pairs:

| status | pairs |
|---|---|
| authorship or same-work relation stated on both sides | 3 |
| stated on one side only | 15 |
| the two documents cross-reference each other but the relation is unstated | 2 |
| silent | 46 |

Of the 15 one-sided ones, several are substantively complete and only
one-sided in the bookkeeping sense the SCHEMA warns about — it asks for the
declaration on **both** records of a pair, because a reviewer who meets the
undeclared side first cannot tell a legitimate relation from an unexamined one.
The declarations found, by cluster:

- **Uniacke RPS24 hypoxia**, four documents: PRO-288, PRO-302, PRO-307,
  PRO-308, PRO-317. The fullest and best-worded set in the file.
- **Magadi RPS24 neurodegeneration**, preprint and journal: PRO-282 (with an
  explicit action for the orchestrator about the bibkey), PRO-283, PRO-293.
- **Kerry RPS24 autophagy**, preprint and journal: PRO-281.
- **Chung RPS24**, three documents: PRO-285 ("four of the five authors
  recur, so this is not an independent confirmation"), PRO-287.
- **CCSB isoform interactome**, `PMC5591010` against `PMC11014633` and
  `62346183`: PRO-116 ("Shares two authors, Lambourne and Vidal ... the two
  works are not independent"), PRO-117, PRO-118, PRO-122, PRO-148, PRO-101.
- **ncORF consortium**, `PMC13010147` against `bio_dd6f4fc16e2a`: PRO-185
  ("shares many authors with those, so they are not independent"), PRO-186,
  PRO-189; and `PMC10721188` against `bio_dd6f4fc16e2a`: PRO-193, which is the
  only declaration in the file that cites the byline line it was read at.
- **Deep proteome against ribosome profiling**, `PMC10713452` against
  `54701898`: PRO-214 and PRO-215. PRO-215 is a record whose entire purpose is
  the authorship overlap, and it is correct: I confirm Weatheritt and Blencowe
  on byline L3 of `PMC10713452`; the `54701898` side is abstract-only, and
  PRO-215's own route to it — the reference entry at `PMC10713452` L172 — is
  better evidence than the metadata field.
- **Sheynkman long-read proteogenomics**, `PMC12047184` against `PMC8892804`:
  PRO-386, which names the three shared people and the byline line.
- **Mayr 3'UTR**, `33834255` against `PMC4697748`: PRO-279.

Negative declarations in the file, each of which I checked rather than
assumed. Four hold, one fails, two are incomplete:

| record | declaration | verdict |
|---|---|---|
| PRO-177 | "The two papers share no authors" (`bio_68c4bad06c08` vs `PMC7156646`) | **holds**, both bylines read, no overlap |
| PRO-201 | "the two papers share no authors" (`PMC5836368` vs `PMC10713452`) | **holds**, both bylines read, no overlap |
| PRO-226 | "share a dataset but not authors or laboratory" | **holds**, both bylines read |
| PRO-157 | "by a group sharing no authors with it" (`PMC6114036` vs `PMC11014633`) | **holds**, both bylines read |
| PRO-362 / PRO-366 | "a different laboratory" / "an unrelated laboratory" | **holds**, both bylines read, no shared name and no shared affiliation line |
| PRO-376 | "by a laboratory unconnected with the chapter's partition" | **holds** against `PMC12047184`; see finding 9 for the undeclared Burge link to `PMC3847777` |
| PRO-178 | "by a group that authored none of the five" | true as written, **incomplete**: finding 5 |
| PRO-219 | "whether these are the same authors as PRO-218 was not established from anything read" | **stale**: the resolved metadata establishes it, finding 1 |
| PRO-385 | "An earlier and independent examination" (claim), "the dissenting independent voice" (note) | **fails**: finding 1 |

## Overlaps I judged to carry no consequence, and why

Stated in full, because deciding that an overlap carries nothing is what keeps
the chapter from auditing bylines for their own sake. In a field this size a
shared mid-list name is near-constant and a constant carries no information.
The test applied: does any record set the two documents side by side, as
corroboration, as a comparison, as a replication, or as a standard against a
judged project?

- **`P62847` / `P62849` on "UniProt Consortium".** Not a person. Two UniProt
  entries for the human and mouse protein, curated by the same body by
  definition. The relevant caveat about those two records is the one
  notes-ch11.md already raises — whether to cite them publicly at all — and it
  is not an independence question.
- **The three surname-plus-initial matches that resolve to different people at
  the bylines.** Each was a pair in the metadata matrix and is not an overlap:
  `PMC13136898` / `PMC6961840` is **Ruben Shrestha** (Carnegie Institution,
  plant proteomics) against **Rajani Shrestha** (Stanford); `PMC4965872` /
  `PMC5836368` is **Xi Wang** against **Xiaojing Wang**; `PMC6158760` /
  `PMC8563012` is **Meeyeon Park** against **Madeline Park**. I decline all
  three, and they are the reason the byline pass was worth running.
- **The six matches that remain surname-plus-initial because no byline exists
  to discriminate them, and which I decline on that basis.** `103512582` /
  `18635717` on "Roe, B. A. / Roe, B."; `119260823` / `18635717` on "Guigo, R.
  / Guigó, R."; `177026896` / `18635717` on "Lee, C. Q. / Lee, C. M.", where
  the middle initials differ; `18635717` / `bio_7cb3e4f0b587` on "Nguyen, D. Y.
  / Nguyen, D.", where the byline of the second is "Daniel Nguyen" and the
  first is a 174-name roster entry with a different middle initial; `38825505`
  / `PMC4299517` on "Zhang, J. / Jiajing Zhang"; and `18635717` /
  `PMC11014633` on "Li, G. / Guangyuan Li". In every case one side is
  `18635717` or `38825505`, abstract-only, and the match is a single mid-list
  name in a consortium roster. **Marked as surname-plus-initial matches and
  nothing more**, on the chapter 10 precedent where a reviewer correctly
  declined a single-initial match on a common surname.
- **`18635717` / `PMC8563012` on Kerwyn Casey Huang and Qiqing Li**, and the
  two consortium rosters generally. These appear only because `PMC8563012`'s
  byline carries the full 162-name Tabula Sapiens roster that its metadata
  field contracts to a token. Roster membership on a tissue atlas is not
  involvement in the result either paper is cited for; `PMC8563012` is cited at
  PRO-063 to PRO-065 for RPS24 splicing by tissue compartment and `18635717` at
  PRO-357 for gene-level RNA-protein discordance, and nothing pairs them.
- **`119260823` with `PMC13010147`, `bio_dd6f4fc16e2a` and `PMC11014633` on
  Frankish, and with the two consortium papers on Orchard.** Annotation and
  curation staff appear on a great many annotation papers; this is the
  near-constant the standard warns about. No record sets the 2007 ENCODE paper
  beside any of the three.
- **`PMC13010147` / `PMC4298651` and `bio_dd6f4fc16e2a` / `PMC4298651` on
  Martin and Vizcaíno.** Byline-confirmed and institutionally confirmed, and
  still carrying nothing: PRO-210 uses `PMC4298651` for a search-space count,
  which no record weighs against the ncORF peptide evidence.
- **`bio_68c4bad06c08` / `bio_dd6f4fc16e2a` on Calviello and Ohler.** Real and
  byline-confirmed on both sides. Ranked as a table line rather than a finding
  because a 41-name consortium byline is weak evidence of a shared interest in
  any particular result, and the records do not weigh ORFquant's own numbers
  against the consortium's. It is listed under finding 5 only as context for
  the benchmark question, not as the finding.
- **`PMC11155197` / `PMC13010147` and `PMC11155197` / `bio_dd6f4fc16e2a` on
  Thomas F Martinez.** Same reasoning. The consequential version of the
  `PMC11155197` independence question is about the group's own data and its own
  prior tool use, which is finding 5, not about the consortium byline.
- **`29785618` / `bio_dd6f4fc16e2a` on Ingolia**, **`PMC12207440` /
  `PMC5995920` and `PMC12686416` / `PMC5995920` on Bin Tian**, **`103387344` /
  `PMC3045584` on Tompa and Kalmar**, **`119260823` / `PMC3045584` on Hegyi**,
  **`38825505` / `PMC13010147` on Gerstein and Rozowsky**, **`PMC3250501` /
  `PMC3847777` on Burge** and **`PMC4965872` / `PMC7392665` on Wei Chen**: all
  real to the extent stated above, none of them bearing on a sentence any
  record currently writes. Recorded so a later pass that does pair any of these
  documents knows.
- **The GSE72064 reuse between ORQAS and RiboTxAlign.** Real shared input, no
  shared authors, no record pairing them. See the shared-data section.

## What I could not settle

- **Twenty-seven of the eighty documents have no byline in this corpus**, so
  every overlap resting on them rests on the Crossref-resolved metadata field.
  That includes two of the four findings above that I rank highest: finding 1
  rests entirely on metadata on all three documents, and finding 2 rests on
  metadata for the `62346183` half. Nothing in this corpus can promote those to
  byline evidence; the published versions would have to be read elsewhere.
- **Whether the three preprint-versus-journal author-list differences are
  additions or corrections.** `bio_dd6f4fc16e2a` gained 21 names, `PMC11014633`
  gained 5 and lost 1, `bio_ea2f2a326e66` gained 8 between the text read and
  the Crossref record. Published-version bylines are not held here, so I cannot
  say whether, for example, Baranov became an author of the Nature version
  after being thanked in the preprint, which is the natural reading, or whether
  Crossref is wrong. Every pair that depends on one of those 21, 5 or 8 names
  is flagged rather than asserted.
- **Whether `62346183` and `PMC11014633` are the same laboratory** rather than
  overlapping author groups at one centre. `PMC11014633`'s affiliation block
  names CCSB at Dana-Farber; `62346183` is abstract-only with no affiliation
  block and no byline. And no document in this corpus maps an individual author
  to an individual affiliation line or designates a corresponding author, so
  every institutional statement in this file is about the block as a whole and
  the "same people" step is this project's reading.
- **Whether the five tools benchmarked in `PMC11155197` include any whose
  authors are co-authors of Martinez outside the two consortium papers.** I
  checked the five reference entries at L103-L119 and the byline, and found the
  ORFquant link only. A wider co-authorship check would need author lists this
  corpus does not hold for the RibORF, Ribo-TISH and RiboCode papers.
- **Shared input data for the 25 abstract-only documents and the three
  full-text documents with no byline.** An accession grep cannot reach an
  abstract, so the negative result for `62346183`, `67740653`, `119260823`,
  `18635717`, `177026896`, `39616461` and the rest is "not checkable", not
  "none".
- **Whether `PMC13010147`'s nine pooled studies include any other chapter 11
  document besides `177026896`.** L95 and L96 name them only by reference
  number [4-12] and point at Supplementary Table S1, which I did not retrieve.
  Reference [12] is identified above from the L92 description; the other eight
  are not.
- **Affiliation overlap generally.** 53 documents carry an affiliation block,
  usually from L4. I read the block of every document named in a finding and
  report institutional overlap where I found it. I did not compute a full
  pairwise affiliation matrix, because without an author-to-affiliation mapping
  a shared institution line between two 40-author papers is weaker evidence
  than a shared byline name and would generate noise at the scale this pass is
  meant to reduce.
