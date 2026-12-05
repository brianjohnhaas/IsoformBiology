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
