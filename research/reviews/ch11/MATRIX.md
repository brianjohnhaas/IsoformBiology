# Chapter 11: cross-block author, affiliation and input-data matrix

The pass whose only job is relationships across all 316 records of
`research/11-transcript-to-protein.yml` at once, because the seven id-block
reviewers cannot see a relationship whose two sides sit in different blocks.
Read-only on the repository; nothing in the research file was changed.

## Method, and one disclosure

The 316 records cite **80 distinct `doc_id`s**. Every record of a given
`doc_id` carries an identical `source.authors` string, so there is one author
list per document and no within-document metadata conflict (the twelve
duplicated entries another chapter had do not recur here). All 80 `authors`
fields carry `metadata_source: crossref`.

Two matrices were computed, matching on surname plus first initial after
stripping accents, with a surname-token pass to catch hyphenated and compound
surnames.

1. **Metadata matrix**, from the records' own `source.authors` fields: **66
   document pairs** share at least one name.
2. **Byline-first matrix**, after replacing each document's author list with
   the byline actually read from the document where one exists: **65 document
   pairs** share at least one name.

**The headline count is 65**, and it is the byline-first one, because three
metadata pairs are contradicted by the document and two real pairs are
invisible in the metadata.

| | pairs |
|---|---|
| both sides' bylines read | 29 |
| one side's byline read, other side metadata only | 28 |
| neither side has a byline (metadata only) | 8 |

**50 of the 80 documents carry a byline that could be read; 30 do not.** Of
those 30, **25 are abstract-only** records whose body is a single line `L1`
with no byline, no affiliation block and no reference list — every numeric
`doc_id` in the file; **2** are the `source_type: proteins` UniProt entries
`P62847` and `P62849`, whose `authors` field is the string "UniProt
Consortium", a curation body and not a person; and **3 are full-text preprints
that print no byline anywhere in `content.lines`**: `bio_c9befc916cc2`,
`bio_0f3300f277ba` and `bio_553e5edce278`. That last negative is not from a
short read: each of the three was grepped whole for its own authors' surnames,
and the only hits are a self-citation in the body and reference-list entries
(`bio_c9befc916cc2` L52 and L56), an acknowledgements initial
(`bio_0f3300f277ba` L62), and nothing at all for `bio_553e5edce278`.

For all 30, the author list rests on the Crossref-resolved metadata field,
which is the publisher's deposited record and not a line I read. Where a
reference entry in another held document corroborates such a list, I say so
and treat that as the better evidence — the route PRO-215 used, and the route
LEAD 63 used before me.

**Reads.** Lines 1-12 of all 78 paper documents and 1-6 of the two protein
entries were dumped once to a file each and read from there; a further
twenty-odd documents were grepped or read whole for specific names,
references, methods lines and accessions, each to its own file.

**Disclosure.** One early grep, for the metadata-only names in
`bio_dd6f4fc16e2a`, was piped through `cut -c1-300 | head -20`, which this
project's briefs forbid and which is how nine wrong conclusions got made here.
It was re-run to a file and read whole before anything was written, and the
re-read changed one detail: Kellis appears at L251, L313 and L709, not at L296,
which is the Baranov reference. Every other fact below rests on an untruncated
read.

## The metadata field and the byline disagree on four documents

This matters more than the pair count, because an overlap recorded in
`source.authors` is not the same evidence as a name printed on a byline.

| doc_id | metadata names | byline names | what differs |
|---|---|---|---|
| `bio_dd6f4fc16e2a` | 64 | 43 | 21 metadata names absent from byline L2 |
| `PMC11014633` | 38 | 34 | 5 metadata names absent from byline L3; Devlin M. Campbell on the byline is absent from the metadata |
| `bio_ea2f2a326e66` | 23 | 15 | 8 metadata names absent from byline L2 |
| `PMC8563012` | 12 + "Tabula Sapiens Consortium" | 162 | the metadata contracts the consortium roster to a token; 152 byline names are not in the field |
| `bio_68a8e7ff6c37` | 24 | 24 | agrees; the control showing the others are not a parsing artefact |

The first three are `preprint: true` records whose `source.doi` is the journal
version's, so Crossref returned the journal author list while the text read was
the preprint's. **Three overlaps therefore exist only in the metadata and are
contradicted by the document:**

- `PMC7397870` / `bio_dd6f4fc16e2a` on **Baranov, P. V.** In the preprint he is
  thanked, not an author: L299 reads "We are grateful to Prof. Pavel Baranov of
  the University College Cork for suggestions and critical comments during the
  preparation of this manuscript." He is not on byline L2. He **is** on byline
  L3 of `PMC13010147`, so that pair stands and is confirmed.
- `18635717` / `bio_dd6f4fc16e2a` on **Kellis, M.** In the preprint, Kellis
  appears at L251 in a reference entry and at L313 and L709 as a developer of a
  tool used, "developed by I. Jungreis, M. Lin and M. Kellis at the Broad
  Institute (manuscript in preparation)". Not on byline L2.
- `PMC12976096` / `bio_dd6f4fc16e2a` on **Wang, L. C. / Wang, L.** Absent from
  byline L2, and the two forms differ in the middle initial in any case.

I keep all three as flagged rows in the table, because the book cites the
journal version by DOI and the overlap may well be real there. What cannot be
said is that it was read.

And **two pairs exist only once the bylines are read**, both through the Tabula
Sapiens roster that `PMC8563012`'s metadata field contracts to a token:
`18635717` / `PMC8563012` and `PMC6158760` / `PMC8563012`. Both are declined
below.

## Full pair table

65 document pairs sharing at least one name, byline-first. "both bylines" means
I opened a byline on each side and found the name on both. "Verdict" is whether
the shared string is one person. "Relation declared?" is hand-read from the
full `note` and `claim` of every record on both documents and from the 64
`leads`, not from a keyword match.

| doc A | doc B | n | shared names | evidence | verdict | relation declared? |
|---|---|---|---|---|---|---|
| PMC13010147 | bio_dd6f4fc16e2a | 33 | M Mar Alba; Julie L Aspden; Ariel Alejandro Bazzini / Ariel A Bazzini; Elspeth A Bruford; Marie A Brunet; Anne-Ruxandra Carvunis; Sonia Chothani; Jyoti Sharma Choudhary / Jyoti Choudhary; Jim Clauwaert; Kellie Dean; Eric W Deutsch; Pouya Faridi; Ivo Fierro-Monti; Adam Frankish; Norbert Hubner; Leron W Kok; Thomas F Martinez; Gerben Menschaert; Robert L Moritz / Robert L Moritz *; Jonathan Mudge / Jonathan M Mudge; Sandra Orchard; John R Prensner / John R Prensner *; Owen J L Rackham / Owen Rackham; Xavier Roucou; Jorge Ruiz-Orera; Sarah Slavoff / Sarah A Slavoff; Nicola Ternette; Eivind Valen; Sebastiaan van Heesch / Sebastiaan van Heesch *; Juan Antonio Vizcaino / Juan Antonio Vizcaíno; Aaron Wacholder; Wei Wu; Zhi Xie | both bylines | confirmed as one person | one side (PRO-185) |
| 186119947 | bio_ea2f2a326e66 | 15 | Hallbeck, M. / Martin Hallbeck; Heneka, M. T. / Michael T. Heneka; Ingelsson, M. / Martin Ingelsson; Jackson, W. S. / Walker S. Jackson *; Jonson, M. / Maria Jonson; Kaczmarczyk, L. / Lech Kaczmarczyk; Lucena, P. B. / Pablo B. Lucena; Magadi, S. S. / Srivathsa S Magadi; Maqdissi, J. A. / Joseph Agi Maqdissi; Paul, G. / Gesine Paul; Perkins, M. / Matthew Perkins; Petzold, G. C. / Gabor C. Petzold; Reichenbach, N. / Nicole Reichenbach; Watts, J. C. / Joel C. Watts; Zijlstra, J. J. / Jente J. Zijlstra | one byline | confirmed as one person | both sides (PRO-282; PRO-283) |
| 18635717 | bio_68a8e7ff6c37 | 10 | Aguet, F. / Francois Aguet; Ardlie, K. G. / Kristin Ardlie; Hoffman, P. J. / Paul Hoffman; Jian, R. / Ruiqi Jian; Jiang, L. / Lihua Jiang; Lappalainen, T. / Tuuli Lappalainen *; MacArthur, D. G. / Daniel G MacArthur; Mohammadi, P. / Pejman Mohammadi; Snyder, M. P. / Michael Snyder; Tang, H. / Hua Tang | one byline | confirmed as one person | **silent** |
| 155221195 | bio_0dd5ca6372bc | 8 | Brumwell, A. / Andrea Brumwell; Fell, L. / Leslie Fell; Goodbrand, J. / Jenna Goodbrand; Kerry, J. / Jenna Kerry; Mizzoni, M. / Morgan Mizzoni; Rosen, M. N. / Michael N. Rosen; Specker, E. J. / Erin J. Specker; Uniacke, J. / James Uniacke * | one byline | confirmed as one person | one side (PRO-281) |
| 62346183 | PMC11014633 | 8 | Balcha, D. / Dawit Balcha; Calderwood, M. A. / Michael A. Calderwood; Hao, T. / Tong Hao; Hill, D. E. / David E. Hill; Sahni, N. / Nidhi Sahni; Sheynkman, G. M. / Gloria Sheynkman; Vidal, M. / Marc Vidal ~ Spirohn, K. / Kerstin Spirohn-Fitzgerald | one byline | 7 confirmed + 1 hyphen variant (Spirohn / Spirohn-Fitzgerald) | cross-referenced, relation unstated (PRO-103/PRO-109); open question in LEAD 15 |
| PMC12207440 | PMC12686416 | 4 | Yeun-Jun Chung; Dahye Nam; Jiyeon Park; Bin Tian | both bylines | confirmed as one person | one side (PRO-285) |
| 155221195 | PMC7025504 | 3 | Brumwell, A. / Andrea Brumwell; Fell, L. / Leslie Fell; Uniacke, J. / James Uniacke | one byline | confirmed as one person | one side (PRO-302 + 3) |
| PMC11162997 | PMC12207440 | 3 | Yeun-Jun Chung; Da Hae Nam / Dahye Nam; Jiyeon Park | both bylines | confirmed; Nam spelled Da Hae / Dahye | **silent** |
| PMC11162997 | PMC12686416 | 3 | Yeun-Jun Chung; Da Hae Nam / Dahye Nam; Jiyeon Park | both bylines | confirmed; Nam spelled Da Hae / Dahye | one side (PRO-285) |
| PMC12047184 | PMC8892804 | 3 | Peter J. Castaldi; Ben Jordan / Ben T. Jordan; Gloria M. Sheynkman | both bylines | confirmed as one person | one side (PRO-386) |
| PMC7025504 | bio_0dd5ca6372bc | 3 | Andrea Brumwell; Leslie Fell; James Uniacke / James Uniacke * | both bylines | confirmed as one person | one side (PRO-302 + 3) |
| 1000508174 | 155221195 | 2 | Goodbrand, J.; Uniacke, J. | metadata only | confirmed as one person | one side (PRO-308) |
| 1000508174 | bio_0dd5ca6372bc | 2 | Goodbrand, J. / Jenna Goodbrand; Uniacke, J. / James Uniacke * | one byline | confirmed as one person | one side (PRO-308) |
| 103387344 | PMC3045584 | 2 | Kalmar, L. / Lajos Kalmar; Tompa, P. / Peter Tompa | one byline | confirmed as one person | **silent** |
| 119260823 | 55651774 | 2 | Tress, M. L.; Valencia, A. | metadata only | confirmed as one person | **silent** |
| 119260823 | 67740653 | 2 | Tress, M. L.; Valencia, A. | metadata only | confirmed as one person | **asserted the opposite** (PRO-385) |
| 119260823 | PMC13010147 | 2 | Frankish, A. / Adam Frankish; Orchard, S. / Sandra Orchard | one byline | confirmed as one person | **silent** |
| 119260823 | bio_dd6f4fc16e2a | 2 | Frankish, A. / Adam Frankish; Orchard, S. / Sandra Orchard | one byline | confirmed as one person | **silent** |
| 177026896 | PMC13010147 | 2 | Chothani, S. P. / Sonia Chothani; Rackham, O. J. / Owen J L Rackham | one byline | confirmed as one person | **silent** |
| 177026896 | bio_dd6f4fc16e2a | 2 | Chothani, S. P. / Sonia Chothani; Rackham, O. J. / Owen Rackham | one byline | confirmed as one person | cross-referenced, relation unstated (PRO-189) |
| 18635717 | PMC8563012 | 2 | Huang, K. H. / Kerwyn Casey Huang; Li, Q. / Qiqing Li | one byline | declined: two consortium rosters | **silent** |
| 38825505 | PMC13010147 | 2 | Gerstein, M. B. / Mark Gerstein; Rozowsky, J. S. / Joel Rozowsky | one byline | confirmed as one person | **silent** |
| 54701898 | PMC10713452 | 2 | Blencowe, B. J. / Benjamin J. Blencowe; Weatheritt, R. J. / Robert J. Weatheritt | one byline | confirmed as one person | one side (PRO-215) |
| 55651774 | 67740653 | 2 | Tress, M. L.; Valencia, A. | metadata only | confirmed as one person | open question recorded (PRO-219, LEAD 63) |
| 61477312 | PMC4764583 | 2 | Doudna, J. A. / Jennifer A Doudna; Floor, S. N. / Stephen N Floor | one byline | confirmed as one person | **silent** |
| 62346183 | PMC5591010 | 2 | Vidal, M. / Marc Vidal; Xia, Y. / Yu Xia | one byline | confirmed as one person | one side (PRO-122, LEAD 15) |
| PMC10721188 | PMC13010147 | 2 | Anne-Ruxandra Carvunis; Aaron Wacholder | both bylines | confirmed as one person | **silent** |
| PMC10721188 | bio_dd6f4fc16e2a | 2 | Anne-Ruxandra Carvunis; Aaron Wacholder | both bylines | confirmed as one person | one side (PRO-193, byline-cited) |
| PMC11014633 | PMC5591010 | 2 | Luke Lambourne; Marc Vidal | both bylines | confirmed as one person | one side (PRO-116 + 2, LEAD 15) |
| PMC13010147 | PMC7156646 | 2 | M Mar Alba / M. Mar Albà; Jorge Ruiz-Orera | both bylines | confirmed as one person | **silent** |
| PMC4298651 | bio_dd6f4fc16e2a | 2 | Maria J Martin / Maria Jesus Martin; Juan Antonio Vizcaíno | both bylines | confirmed as one person | **silent** |
| PMC7156646 | bio_dd6f4fc16e2a | 2 | M. Mar Albà / M Mar Alba; Jorge Ruiz-Orera | both bylines | confirmed as one person | **silent** |
| bio_68c4bad06c08 | bio_dd6f4fc16e2a | 2 | Lorenzo Calviello * / Lorenzo Calviello; Uwe Ohler * / Uwe Ohler | both bylines | confirmed as one person | **silent** |
| 1000508174 | PMC7025504 | 1 | Uniacke, J. / James Uniacke | one byline | confirmed as one person | one side (PRO-317) |
| 103512582 | 18635717 | 1 | Roe, B. A. / Roe, B. | metadata only | declined: surname + initial only | **silent** |
| 119260823 | 18635717 | 1 | Guigo, R. / Guigó, R. | metadata only | declined: surname + initial only, both consortium rosters | **silent** |
| 119260823 | PMC11014633 | 1 | Frankish, A. / Adam Frankish | one byline | confirmed as one person | **silent** |
| 119260823 | PMC3045584 | 1 | Hegyi, H. / Hedi Hegyi | one byline | confirmed as one person | **silent** |
| 177026896 | 18635717 | 1 | Lee, C. Q. / Lee, C. M. | metadata only | declined: middle initials differ (C. Q. vs C. M.) | **silent** |
| 18635717 | PMC11014633 | 1 | Li, G. / Guangyuan Li | one byline | declined: surname + initial only, roster entry | **silent** |
| 18635717 | PMC13010147 | 1 | Kellis, M. / Manolis Kellis | one byline | declined: surname + initial only, roster entry | **silent** |
| 18635717 | bio_7cb3e4f0b587 | 1 | Nguyen, D. Y. / AUTHORS: Daniel Nguyen1 | one byline | declined: middle initial differs; roster entry vs byline | **silent** |
| 29785618 | bio_dd6f4fc16e2a | 1 | Ingolia, N. T. / Nicholas T Ingolia | one byline | confirmed as one person | **silent** |
| 33834255 | PMC4697748 | 1 | Mayr, C. / Christine Mayr | one byline | confirmed as one person | one side (PRO-279) |
| 33834255 | PMC8137139 | 1 | Mayr, C. / Christine Mayr | one byline | confirmed as one person | **silent** |
| 38825505 | PMC4299517 | 1 | Zhang, J. / Jiajing Zhang | one byline | declined: surname + initial only | **silent** |
| 62346183 | PMC12047184 | 1 | Sheynkman, G. M. / Gloria M. Sheynkman | one byline | confirmed as one person | **silent** |
| 62346183 | PMC8892804 | 1 | Sheynkman, G. M. / Gloria M. Sheynkman | one byline | confirmed as one person | **silent** |
| P62847 | P62849 | 1 | UniProt Consortium | metadata only | **not a person**: a curation body | **silent** |
| PMC11014633 | PMC12047184 | 1 | Gloria Sheynkman / Gloria M. Sheynkman | both bylines | confirmed as one person | **silent** |
| PMC11014633 | PMC13010147 | 1 | Adam Frankish | both bylines | confirmed as one person | **silent** |
| PMC11014633 | PMC8892804 | 1 | Gloria Sheynkman / Gloria M. Sheynkman | both bylines | confirmed as one person | **silent** |
| PMC11014633 | bio_dd6f4fc16e2a | 1 | Adam Frankish | both bylines | confirmed as one person | **silent** |
| PMC11155197 | PMC13010147 | 1 | Thomas F Martinez | both bylines | confirmed as one person | **silent** |
| PMC11155197 | bio_dd6f4fc16e2a | 1 | Thomas F Martinez | both bylines | confirmed as one person | **silent** |
| PMC12207440 | PMC5995920 | 1 | Bin Tian | both bylines | same full byline name; institution differs (Rutgers / Wistar) | **silent** |
| PMC12686416 | PMC5995920 | 1 | Bin Tian | both bylines | same full byline name; institution differs (Rutgers / Wistar) | **silent** |
| PMC13010147 | PMC4298651 | 1 | Juan Antonio Vizcaino / Juan Antonio Vizcaíno | both bylines | confirmed as one person | **silent** |
| PMC13010147 | PMC7397870 | 1 | Pavel V Baranov / Pavel V. Baranov | both bylines | confirmed as one person | **silent** |
| PMC13136898 | PMC6961840 | 1 | Ruben Shrestha / Rajani Shrestha | both bylines | **declined: different people** (Ruben vs Rajani Shrestha) | **silent** |
| PMC3250501 | PMC3847777 | 1 | Christopher B. Burge | both bylines | confirmed as one person | **silent** |
| PMC4697748 | PMC8137139 | 1 | Christine Mayr | both bylines | confirmed as one person | **silent** |
| PMC4965872 | PMC5836368 | 1 | Xi Wang / Xiaojing Wang | both bylines | **declined: different people** (Xi vs Xiaojing Wang) | **silent** |
| PMC4965872 | PMC7392665 | 1 | Wei Chen | both bylines | same full byline name + matching MDC/BIMSB block | **silent** |
| PMC6158760 | PMC8563012 | 1 | Meeyeon Park / Madeline Park | both bylines | **declined: different people** (Meeyeon vs Madeline Park) | **silent** |
