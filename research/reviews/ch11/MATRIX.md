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

Of the 65 rows I **decline 12** as not an overlap of one person: 3 where the
bylines name different people, 8 that stay surname-plus-initial because no
byline exists on at least one side, and 1 that is a curation body. **53 are
confirmed or near-confirmed overlaps**, of which 2 rest on a spelling variant
of one name and 1 on a hyphenated-surname variant.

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

## Ranked findings: what follows from the overlap

Ranked by consequence, not by the size of the intersection. A pair that shares
names and bears on nothing is a line in the table above and not a finding.

### 1. A record's claim sentence calls a paper "independent" of a paper whose first author it shares, and the question had been recorded as open

`119260823` (the ENCODE pilot protein complement, 2007; PRO-158, PRO-385),
`67740653` (most highly expressed genes have one dominant isoform, 2015;
PRO-218, PRO-352) and `55651774` (a 2017 review, "Alternative splicing may not
be the key to proteome complexity"; PRO-219) all carry **Tress, M. L.** and
**Valencia, A.** in `source.authors`. All three are abstract-only.

PRO-385's **claim sentence** opens "An earlier and independent examination of
annotated alternative isoforms...", and its note calls it "the dissenting
independent voice" and "the opposite pole from PRO-352". PRO-352 is
`67740653`. They are not opposite poles held by different parties.

**This was recorded as an open question and I have closed it.** LEAD 63 says:
"The dominant-isoform paper (PRO-352) and the ENCODE protein complement paper
(PRO-385) are both abstract-only here, so neither carries an author list in the
corpus... Reference lists elsewhere in the corpus give the former's authors as
Ezkurdia, Rodriguez, Carrillo-de Santa Pau, Vazquez, Valencia and Tress;
whether the latter shares authors with it I could not" establish.
`research/reviews/notes-ch11.md` says the same under "A possible shared
laboratory the chapter must not assume away", and ends "Do not present them as
two independent readings until it is checked." It is now checked:

- **`PMC3045584` L138**, reference 22: "Tress ML Martelli PL Frankish A Reeves
  GA Wesselink JJ Yeats C Olason PI Albrecht M Hegyi H Giorgetti A ... The
  implications of alternative splicing in the ENCODE protein complement Proc.
  Natl Acad. Sci. USA 2007 104 5495 5500". Title, journal, year, volume and
  pages match `119260823`. **Tress ML is its first author, read at a document.**
  (Valencia on `119260823` remains metadata-only: the entry is truncated at ten
  names and she is far down a 46-name list.)
- **`PMC10713452` L160, `PMC6114036` L157 and `PMC8892804` L148** all carry
  "Tress ML Abascal F Valencia A, Alternative splicing may not be the key to
  proteome complexity, Trends Biochem Sci 2017 42 98-110". That is `55651774`,
  and its three-name author list is confirmed from three separate documents.
- **`PMC6114036` L191 and L195, and `PMC12047184` L177** carry APPRIS and
  homologous-exon references naming Ezkurdia I, Rodriguez JM, Vázquez J,
  Valencia A and Tress ML together, which is `67740653`'s author set minus one.

So the chapter's sceptical pole, read as three sources, is one group's position
restated across a decade, and PRO-219's note that "whether these are the same
authors as PRO-218 was not established from anything read" is now stale against
its own record block. **The word "independent" has to come out of PRO-385's
claim sentence**: a claim that asserts independence needs evidence of
independence, and there is none. Stating the relation is legitimate in the
book's own voice; it cannot be smuggled in behind a citation, and per SCHEMA it
is this project's judgement, not a finding of any paper.

### 2. The standard the chapter's dominant-isoform result calls "completely orthogonal" is co-authored by two of that result's own authors

`67740653`'s abstract (its only line, L1, read whole) states that its dominant
protein isoforms "coincided overwhelmingly with the reference isoforms selected
by two completely orthogonal sources, the consensus coding sequence variants...
and the principal isoforms from the APPRIS database". PRO-352's note carries
this as "Those authors also report that the dominant isoforms agreed with the
CCDS and APPRIS reference isoforms, on the same line."

APPRIS is not orthogonal to those authors. **`PMC6114036` L191**, reference 37:
"Rodriguez JM, Rodriguez-Rivas J, Di Domenico T, Vázquez J, **Valencia A, Tress
ML**. APPRIS 2017: principal isoforms for multiple gene sets." And
**`PMC12047184` L177**, reference 42: "Rodriguez JM, Maietta P, **Ezkurdia I**,
Pietrelli A, Wesselink J-J, Lopez G, **Valencia A, Tress ML**. 2013. APPRIS:
annotation of principal and alternative splice isoforms." Both are read at
documents, and both carry Valencia and Tress, who are `67740653`'s fifth and
sixth authors, plus Ezkurdia, who is its first, and Rodriguez JM, who is its
second.

This is the brief's "a standard, truth set or benchmark that is the judged
project's own work", and it is the strongest instance in the chapter.
Consequence: the record must not carry the paper's phrase "completely
orthogonal" forward, because one of the two orthogonal sources is the same
group's own annotation method; and `PMC13010147` uses APPRIS scores to pick
host transcripts (L100, reference [44] at L211 being the same APPRIS 2017
paper), so APPRIS is a common substrate under several chapter 11 numbers rather
than an outside check on any of them. The CCDS half of the paper's claim is not
affected by this.

I decline to assert that `67740653`'s "Rodriguez, J. M." and the APPRIS papers'
"Rodriguez JM" are one person: that is a surname plus two initials on a common
surname. The finding does not need it, because Valencia and Tress carry it.

### 3. Two interaction results the records weigh against each other share eight authors including the earlier paper's last author, and that question too had been recorded as uncheckable

`62346183` (Yang et al., widespread expansion of interaction capabilities,
2016; PRO-101 to PRO-103) and `PMC11014633` (Lambourne et al., TF isoform
properties; PRO-105 to PRO-149) share **Vidal, M.** (last author of the 2016
paper), **Hill, D. E.**, **Calderwood, M. A.**, **Hao, T.**, **Balcha, D.**,
**Sahni, N.** and **Sheynkman, G.**, plus **Spirohn, K. / Kerstin
Spirohn-Fitzgerald**, which I record as a hyphenated-surname variant and not as
an asserted identity. `PMC11014633` is byline-verified at L3 and its
affiliation block L4 is "Center for Cancer Systems Biology (CCSB), Dana-Farber
Cancer Institute"; `62346183` is abstract-only, so that half rests on the
metadata field.

**LEAD 15 states the question and reports it unanswerable**: "ghadie2017
isoforminteractome and lambourne2025tfisoforms share two authors, Luke
Lambourne and Marc Vidal... Whether the 2016 experimental isoform interactome
shares authors with either could not be checked, because its corpus record
carries no author list at all." The Crossref resolution has since filled that
field, and the answer is that `62346183` shares seven confirmed names with
`PMC11014633` and two with `PMC5591010`. LEAD 21 points the same way from a
paper that was read and not recorded: "PMC3996537... Its author list includes
Vidal, Hill and Hao, so it is not independent of ghadie2017isoforminteractome
or lambourne2025tfisoforms."

Consequence, in two directions.

- **The disagreement.** PRO-103 records the 2016 authors' reading that
  alternative isoforms "sit in an interaction network like separate proteins",
  and its note says it is kept separate "because PRO-110 and PRO-111 report a
  later experiment whose directly comparable measurement partly disagrees with
  this reading". PRO-109's note says "it points the other way from PRO-103".
  A group revisiting and partly reversing its own earlier reading is a
  different thing from an outside correction, and the chapter should not read as
  the second.
- **The corroboration, which is sharper.** PRO-102 (most isoform pairs share
  fewer than half their partners, 2016) and PRO-111 / PRO-113 (two-thirds differ
  in at least one activity; 91 per cent differ in at least one property, 2025)
  are the two results most likely to be set side by side as the quantitative
  case that isoforms differ. They are not two independent measurements of it.

The pair is classified "cross-referenced, relation unstated": PRO-103 and
PRO-109 point at each other and neither mentions the overlap. The adjacent
relationships *are* declared — PRO-116 on `PMC5591010` against `PMC11014633`,
PRO-122 on `PMC5591010` against `62346183` ("the agreement is therefore between
two largely non-overlapping gene sets analysed by partly overlapping author
groups"). The pair with eight shared names is the one left silent.

### 4. The five-tool benchmark runs on ribosome-profiling data generated by its own senior author's earlier study, and the record says the opposite of what matters

`PMC11155197` (Tong, Hah, Martinez; PRO-178 to PRO-182) benchmarks RibORF
v0.1, RibORF v1.0, Ribo-TISH, RiboCode and ORFquant. PRO-178's note calls it a
"benchmark of five named tools on one shared dataset by a group that authored
none of the five". The literal statement is true and I confirmed it at the
reference list: none of the three byline names at L3 appears in the five tool
references, which are L106 (RibORF v0.1: Ji Z, Song R, Regev A et al.), L116
(RibORF v1.0: Ji Z), L117 (Ribo-TISH: Zhang P et al.), L118 (RiboCode: Xiao Z
et al.) and L119 (ORFquant: Calviello L, Hirsekorn A, Ohler U).

Three things the paper states that the records do not:

- **L18: "Ribo-seq datasets analyzed in this study were generated in our
  previous study [12], and can be downloaded from the Gene Expression Omnibus
  database repository under accession number GSE125218."** Reference [12] at
  L108 is "Martinez TF, Chu Q, Donaldson C, et al. Accurate annotation of human
  protein-coding small open reading frames. Nat Chem Biol 2020" — the
  benchmarking paper's own last author. **Every number in PRO-178, PRO-179,
  PRO-180 and PRO-181 is measured on that group's own data**, including the
  high- and low-resolution HeLa-S3 and HEK293T sets whose named SRA runs are on
  the same line.
- **L22: "RibORFv0.1 is the oldest tool of those we compared and is the tool we
  have used to annotate microprotein-coding smORFs in our previous studies [12,
  19]."** So one of the five compared tools is the referee's own working tool,
  by the paper's own statement. [19] at L115 is a second Martinez paper.
- **L44**: the Illumina short-read RNA-seq behind PRO-182's long-read-versus-
  short-read annotation comparison was "originally generated in Martinez et al.
  [12]", the same paper. The Nanopore long reads were generated for this study
  from HeLa-S3 in the Salk sequencing core (L41), which is the second author's
  core facility per affiliation L5.

The right correction is not to call PRO-178's note wrong. It is that the
independence question for this document is not tool authorship at all, and the
note's answer to the wrong question reads as a clean bill of health. PRO-179
and PRO-180 are the most exposed, because they report which tools degrade on
lower-quality data and by how much, on that group's own libraries.

Context, not findings. One of the five compared tools is itself a chapter
source: ORFquant is `bio_68c4bad06c08` (PRO-174, PRO-177). The two groups do
share an institution: `bio_68c4bad06c08` L3 is "Berlin Institute for Medical
Systems Biology, Max-Delbrück-Center for Molecular Medicine", and
`PMC7156646` L6 — ORQAS, the method PRO-174 compares against ORFquant — is
"Max Delbrück Center for Molecular Medicine in the Helmholtz Association,
Berlin". `PMC11155197` L88 adds "We also thank Dr Jorge Ruiz Orera for helpful
advice on running ORFquant", Ruiz-Orera being an ORQAS author. None of that is
authorship, and no document maps an author to an affiliation line, so it
qualifies PRO-174's and PRO-177's independence statements without overturning
them. Calviello and Ohler are co-authors of Martinez on `bio_dd6f4fc16e2a`, a
43-name consortium byline, which is too weak to rank. LEAD 26 already makes the
general point for two other documents: "both are tool papers whose benchmarks
were run by the tool's own authors".

### 5. A long-read validation's truth set was produced and analysed by four of its own authors, and the document says so

`bio_68a8e7ff6c37` (GTEx long-read transcriptome; PRO-170) validates its novel
transcripts against mass spectrometry. **L33**: "We validated our novel
transcripts via proteome mass spectrometry data of 32 GTEx samples 32", and
reference 32 at **L98** is "Jiang, L. et al. A Quantitative Proteome Map of the
Human Body. Cell 183, 269-283.e19 (2020)". That is `18635717`, which the
chapter cites separately as PRO-357. L156 and L157 add that the raw files came
from "the GTEx proteomics database" and were re-searched here.

**L62, the author-contribution statement: "LJ, RJ, HT and MS provided and
analyzed the data for the proteomic validation."** Byline L2 of
`bio_68a8e7ff6c37` carries Lihua Jiang, Ruiqi Jian, Hua Tang and Michael
Snyder — the first and last authors of `18635717` and two others. The two
documents share ten names in all; `bio_68a8e7ff6c37`'s byline is verified
(24 of 24) and `18635717` is abstract-only with a 174-name roster, but the link
does not depend on that roster, because one document's own byline and its own
reference entry establish it.

Consequence. PRO-170 is the chapter's peptide-level check on long-read
transcript models. Its note scopes the material relationship carefully — "The
proteomics samples are GTEx samples rather than the same material as the long
reads" — and says nothing about who produced them. A validation whose
validating dataset was produced and analysed by four of the validating paper's
own authors is not a cross-assay check by an outside party, and PRO-170 and
PRO-357 must not be presented as two independent readings of GTEx material.
Silent on both sides.

### 6. A reference catalogue pools a dataset the chapter cites separately, and scores its primary set with that project's own metrics

`PMC13010147` (PRO-185) states at **L95** that it took "seven distinct Ribo-seq
ncORF datasets" from the first catalogue "plus two new Ribo-seq ncORF datasets
that were published in 2022 [12] and 2023 [11]", and at **L96** that ncORFs
were collected "from nine studies [4-12]". I read the reference list: **[12] at
L179 is "Chothani SP, Adami E, Widjaja AA et al"**, which is `177026896`
(PRO-184). **L92** adds that the catalogue gains "ncORFs from the human body
map translation project, extending the coverage of our resource to 11
additional primary human tissues and cell types [12]" — PRO-184's own claim
gives six primary human cell types and five tissues, which is those 11 — and
that the Primary set was designated with "translation signature scores...
(previously used in the human body map translation project [12, 42])". Sonia
Chothani is first author of both documents, byline-confirmed on `PMC13010147`
at L3 and metadata-only on `177026896`; the two name forms differ by a middle
initial, and Rackham's by a third initial.

So PRO-185's 28,359-frame Comprehensive set contains PRO-184's call set, and
the quality metric that selects its 10,127-frame Primary set comes from
PRO-184's project. Neither record says so.

**What this finding does not reach**, and a first draft of this file got it
wrong. The 7,264 frames that PRO-186 to PRO-192 assess are the Phase I
catalogue, which L95 states is the **seven** earlier datasets; [12] joins only
in Phase 2. So PRO-189's 88.7 per cent footprint-support figure is not
checking PRO-184's own footprints. It is not checking the nine pooled datasets
either: **`bio_dd6f4fc16e2a` L159 and L161** state that the manual inspection
of 183 and 699 ncORFs used the **GWIPS-viz** public aggregate browser
("accessed July 5th 2024", "Global Aggregate" tracks). PRO-189 is therefore
sound on this axis, and the finding is confined to PRO-185 and to any sentence
that treats PRO-184 as an outside count against the catalogue. Checked and
clear: none of references [4] to [10] — van Heesch, Ji, Calviello/Mukherjee,
Martinez, Chen, Gaertner, Raj, Sandmann — is another chapter 11 document, so
`177026896` is the only one of the nine the chapter also holds.

### 7. The same work is recorded under two `doc_id`s three times; one of the three is undeclared on both sides

| pair | bibkey | declared |
|---|---|---|
| `155221195` / `bio_0dd5ca6372bc` | kerry2024rps24hypoxia | yes, PRO-281 ("This is the same work as PRO-048 to PRO-051") |
| `186119947` / `bio_ea2f2a326e66` | magadi2025rps24 | yes, PRO-282 and PRO-283, with an action for the orchestrator |
| `61477312` / `PMC4764583` | floor2016tripseq | **no** |

`61477312` is the bioRxiv abstract of the eLife paper held in full at
`PMC4764583`. PRO-354 says it read the preprint abstract and that the recorded
DOI is the journal version's, but it does not say that PRO-248 to PRO-252 are
records of that same paper's full text, and none of those five mentions
PRO-354. A reviewer meeting PRO-354 and PRO-251 separately cannot tell that the
hundred-fold reporter range and the isoform-restricted reporter results come
from one paper, and the shared bibkey means no gate will raise it. Not a false
independence yet; the configuration that produces one.

### 8. The two RPS24 clusters: well declared overall, with one silent pair each, and a shared data download nobody records

**Uniacke, University of Guelph.** `PMC7025504`, `bio_0dd5ca6372bc` /
`155221195` and `1000508174` are a four-document single-laboratory cluster.
James Uniacke is on all four author lists and on the bylines of the two that
have one. The declarations are the best in the file: PRO-288, PRO-302 ("the
last author is shared, so the chapter must not present the two as two groups
raising the same idea"), PRO-307, PRO-308 ("NOT independent of
kerry2024rps24hypoxia"), PRO-317 ("all three hypoxia records share a source
laboratory"), and notes-ch11.md's "The entire hypoxia strand is one
laboratory". Nothing here is undeclared. This is the standard the rest of the
file should meet.

**Chung, Catholic University of Korea.** `PMC11162997` (PRO-040 to PRO-043),
`PMC12207440` (PRO-044 to PRO-047) and `PMC12686416` (PRO-285 to PRO-287,
PRO-309) share Yeun-Jun Chung, Jiyeon Park and Nam on all three bylines, plus
Bin Tian on two. Nam is spelled "Da Hae Nam" on `PMC11162997` and "Dahye Nam"
on the other two, which I record as a spelling variant rather than an asserted
identity; Chung and Park are identical strings. The affiliation blocks all name
the Precision Medicine Research Center or the Department of Microbiology,
College of Medicine, The Catholic University of Korea. PRO-285 declares it
squarely: "Shares a laboratory with park2024rps24 and nam2025rps24kras: four of
the five authors recur, so this is not an independent confirmation of those
papers."

Two gaps. The `PMC11162997` / `PMC12207440` pair itself is silent — the records
on those two documents, PRO-040 to PRO-047, say nothing, and PRO-285's
declaration lives on the third paper. And the shared data is recorded nowhere:
**`PMC12207440` L35** and **`PMC12686416` L19** each state that CCLE RNA-seq
fastqs were downloaded from the SRA under project **PRJNA523380**.
`PMC12686416` L19 reads "Raw RNA-seq data in fastq format from the Cancer Cell
Line Encyclopedia (CCLE) were downloaded from the Sequence Read Archive (SRA)
under project PRJNA523380". PRO-287's denominator is "fifty-one breast cancer
cell lines from the Cancer Cell Line Encyclopedia". So the two papers'
cell-line counts are two analyses of one download by one group, not two
samplings, and no record says so.

### 9. Christine Mayr's laboratory supplies both a positive 3'UTR result and the methodological negative that undercuts reporter-based 3'UTR work

`PMC4697748` (Berkovits & Mayr, CD47; PRO-274 to PRO-278), `33834255` (Lee &
Mayr, BIRC3; PRO-279) and `PMC8137139` (Mitschka & Mayr, p53; PRO-262 to
PRO-264) all carry Mayr. The first and third are byline-verified ("Christine
Mayr" on both) and both affiliation blocks name the Cancer Biology and Genetics
Program, Memorial Sloan Kettering Cancer Center; `33834255` is abstract-only.

PRO-279 declares the `33834255` / `PMC4697748` link cleanly. The `PMC8137139`
relation is declared nowhere. PRO-262 calls it "the strongest available
explanation for why reporter measurements and endogenous measurements of tail
function disagree", which reads as an outside corrective on the reporter
literature and comes from the laboratory that produced two of the chapter's
reporter-supported positives. This is not a defect in the science — a group
bounding its own method is a point in its favour — but PRO-262 must not be
presented as an external check while PRO-274 is cited as a positive, without
saying they are one laboratory.

### 10. Lower-consequence overlaps that still bear on a specific sentence

- **`PMC10721188` / `PMC13010147`, Carvunis and Wacholder, both bylines read.**
  The sibling leg, `PMC10721188` against `bio_dd6f4fc16e2a`, is declared by
  PRO-193 in the best form in the file: "both of this paper's authors appear in
  the author list read at bio_dd6f4fc16e2a L2", which I confirm. The
  `PMC13010147` leg is the same two people and is silent, so PRO-193's caveat
  should attach to PRO-185 as well.
- **`PMC3250501` / `PMC3847777`, Christopher B. Burge, both bylines, both MIT.**
  PRO-376's "a laboratory unconnected with the chapter's partition" is correct
  against `PMC12047184`. But `PMC3250501` shares its senior author with the
  3'UTR-isoform stability paper behind PRO-254 to PRO-258, and nothing records
  it. Low consequence as the records stand, since the two are cited for
  unrelated quantities; it matters if a later pass pairs them.
- **`PMC4965872` / `PMC7392665`, Wei Chen, both bylines.** `PMC4965872` L4 and
  `PMC7392665` L5 both name the Berlin Institute for Medical Systems Biology at
  the Max Delbrück Center, with near-identical laboratory names. No document
  maps an author to an affiliation line, so "the same Wei Chen" is this
  project's reading of a full byline name plus a matching institution block. No
  consequence found: PRO-366 travels with PRO-362, not with the `PMC4965872`
  records.
- **`PMC12207440` / `PMC5995920` and `PMC12686416` / `PMC5995920`, Bin Tian**,
  full given name on all three bylines, with `PMC5995920` L4 naming Rutgers and
  the two later papers the Wistar Institute. Consistent with one person moving,
  not stated by any document. PRO-261 already declares `PMC5995920` not
  independent of the chapter's other arsenic result; the RPS24 link carries
  nothing, since PRO-261's subject is stress-induced APA.
- **`PMC13010147` / `PMC7156646` and `bio_dd6f4fc16e2a` / `PMC7156646`, M. Mar
  Alba and Jorge Ruiz-Orera, all bylines read**, with the MDC Berlin in both
  affiliation blocks. PRO-164, PRO-166, PRO-168 and PRO-217 declare
  `PMC7156646` as "Same laboratory as PRO-030 to PRO-032", which is the same
  paper and so is a within-paper note. The cross-document fact — two of ORQAS's
  four authors are on both ncORF consortium papers the chapter leans on — is
  undeclared.
- **`PMC13010147` / `PMC4298651` and `bio_dd6f4fc16e2a` / `PMC4298651`, Maria
  Jesus Martin and Juan Antonio Vizcaíno, all bylines read**, EMBL-EBI in both
  affiliation blocks. `PMC4298651` is cited once, at PRO-210, for the tryptic
  search space of UniProt; no record weighs it against the ncORF peptide
  evidence.
- **`119260823` with `PMC13010147`, `bio_dd6f4fc16e2a` and `PMC11014633` on
  Adam Frankish**, and with the two consortium papers on Sandra Orchard.
  Mid-list in every case. The Frankish link on `119260823` is byline-confirmed
  on one side and corroborated on the other by `PMC3045584` L138, which names
  "Frankish A" third in the ENCODE 2007 entry.
- **`119260823` / `PMC3045584` on Hegyi.** Confirmed at a document rather than
  from metadata: `PMC3045584`'s own reference 22 at L138 names "Hegyi H" as a
  co-author of `119260823`, and Hegyi is `PMC3045584`'s first author on its
  byline. Still carries nothing: no record pairs the two documents.
- **`PMC12047184`, `PMC8892804`, `PMC11014633` and `62346183` on Gloria
  Sheynkman.** PRO-386 declares the strongest leg properly, naming the shared
  names and the line the byline was read at. The `PMC11014633` and `62346183`
  legs are silent. `PMC12047184` L5 and `PMC8892804` L5 both name the
  Department of Molecular Physiology and Biological Physics, University of
  Virginia.
- **`103387344` / `PMC3045584`, Peter Tompa and Lajos Kalmar**: a same-group
  pair on the disorder-and-splicing argument, one side abstract-only, silent,
  and no record pairs the documents.
- **`38825505` / `PMC13010147`, Mark Gerstein and Joel Rozowsky**: metadata on
  the abstract-only side, byline on the other, two mid-list names, documents
  cited for unrelated things.
- **`29785618` / `bio_dd6f4fc16e2a`, Nicholas T Ingolia**: `29785618` is the
  APEX-seq paper notes-ch11.md identifies as load-bearing for the entry-channel
  claim and unreadable here. Its one shared name with the consortium preprint
  carries nothing. Worth noting alongside it that the footprint browser
  `bio_dd6f4fc16e2a` relies on at L159 and L161, GWIPS-viz, is Baranov's
  (reference 97 at L296), and Baranov is a byline author of `PMC13010147`.

## Shared input data

Computed two ways: a scan of every record's `claim`, `topic` and `note` for
named resources, and an accession grep (`GSE`, `PXD`, `PRJNA`, `PRJEB`, `SRP`,
`E-MTAB`, `phs`, `MSV`, `ERP`, each case spelled out, no `-i`) over all 78
paper documents whole. **The 25 abstract-only documents and the two protein
entries cannot be checked this way at all**, and that includes `62346183`,
`67740653`, `119260823`, `18635717`, `177026896` and `39616461`, several of
which are exactly where a shared dataset would matter most. Every negative
below is "not found in the documents that can be read", never "none".

Accessions appearing in more than one document: **two**.

- **PRJNA523380** (CCLE RNA-seq in the SRA) in `PMC12207440` and
  `PMC12686416`. Finding 8.
- **GSE72064** (mouse hippocampus ribosome profiling) in `PMC7156646`, which
  downloaded it as an input dataset (L52), and in `bio_553e5edce278`, which
  lists it as a data source in its reference block (L100, with an access date).
  So ORQAS (PRO-030 to PRO-032, PRO-164 to PRO-174, PRO-217) and RiboTxAlign
  (PRO-183) are two isoform-level ribosome-profiling methods partly built on
  one public dataset, with no shared author. **No consequence identified**:
  PRO-183's numbers are from simulated footprints with known origin, and no
  record sets a RiboTxAlign measurement beside an ORQAS one as corroboration.
  Recorded so a later pass does not.

Single-document accessions worth naming because a record depends on them:
**GSE125218** at `PMC11155197` L18, the benchmark's own Ribo-seq data, which is
finding 4.

Named resources without an accession. These are shared annotation and reference
substrates rather than shared experiments, and they are why several chapter 11
numbers are not independent of each other even where the authors are:

- **GENCODE** underlies records on eight documents (`PMC11014633`,
  `PMC11155197`, `PMC13010147`, `PMC5591010`, `PMC8892804`, `bio_7cb3e4f0b587`,
  `bio_c9befc916cc2`, `bio_dd6f4fc16e2a`), with the release stated on some and
  not others. PRO-172, PRO-178, PRO-182, PRO-185 and PRO-205 all measure
  against it. Not an independence defect, but a common denominator: any table
  putting these counts side by side has to name each release, per SCHEMA.
- **APPRIS** in `67740653`, `bio_7cb3e4f0b587`, `bio_c9befc916cc2` and
  `PMC13010147` (L100, choosing host transcripts). Finding 2.
- **HI-II-14 and IntAct** in `PMC5591010` (PRO-116 to PRO-121), declared there,
  with the two-network discrepancy recorded.
- **The 3P-seq and 2P-seq data of `PMC3847777`** reused by `PMC4965872`,
  declared by PRO-226 in exactly the right form — "the two studies share a
  dataset but not authors or laboratory" — which I confirm at both bylines (Xi
  Wang, Jingyi Hou, Claudia Quedenau, Wei Chen against Noah Spies, Christopher
  B. Burge, David P. Bartel: no overlap).
- **The GTEx proteome of `18635717` reused by `bio_68a8e7ff6c37`**, finding 5.
- **The nine pooled Ribo-seq datasets of `PMC13010147`**, one of which is
  `177026896`, finding 6.
- **GWIPS-viz** as the footprint evidence behind `bio_dd6f4fc16e2a` L161,
  which is a public aggregate and therefore the reason PRO-189 survives
  finding 6.
- **UniProt** as the isoform source for `PMC5591010` (declared by PRO-116:
  "the denominators are UniProt isoforms and not GENCODE transcripts"),
  `PMC4298651`, `PMC6961840`, `bio_c9befc916cc2` and the two protein entries.

## Relationships the records already declare

Hand-read from the full `note` and `claim` of every record on both sides of
each pair, plus all 64 `leads`. A note that merely cites the other document is
not a declaration, and a regex that matches "independent" or "author list"
picks up PRO-101's "meta.json carries no author list" and PRO-148's "several
independent experiments" as if they were.

| status | pairs |
|---|---|
| authorship or same-work relation stated on both sides | 1 |
| stated on one side only | 15 |
| recorded as an open question nobody could close | 1 |
| the two documents cross-reference each other, relation unstated | 2 |
| **the opposite asserted** | **1** |
| silent | 45 |

So **47 of the 65 pairs carry no statement of the relationship anywhere**
(45 silent plus the 2 cross-referenced ones), one asserts independence that
does not hold, and one is honestly logged as unresolved and is now resolvable.
Only a single pair is declared on both sides, which is what SCHEMA asks for and
what stops a reviewer meeting the undeclared side first from mistaking a
relation for an absence.

The declarations found, by cluster:

- **Uniacke RPS24 hypoxia**, four documents: PRO-288, PRO-302, PRO-307,
  PRO-308, PRO-317. The fullest set in the file.
- **Magadi RPS24 neurodegeneration**, preprint and journal: PRO-282 (with an
  explicit orchestrator action about the bibkey), PRO-283, PRO-293. **The only
  pair declared from both sides.**
- **Kerry RPS24 autophagy**, preprint and journal: PRO-281.
- **Chung RPS24**, three documents: PRO-285, PRO-287 — all on the third paper.
- **CCSB isoform interactome**, `PMC5591010` against `PMC11014633` and
  `62346183`: PRO-116, PRO-117, PRO-118, PRO-122, and LEAD 15 and LEAD 21.
- **ncORF consortium**, `PMC13010147` against `bio_dd6f4fc16e2a`: PRO-185; and
  `PMC10721188` against `bio_dd6f4fc16e2a`: PRO-193, the only declaration in
  the file that cites the byline line it was read at.
- **Deep proteome against ribosome profiling**, `PMC10713452` against
  `54701898`: PRO-215, a record whose entire purpose is the authorship overlap.
  It is correct: Weatheritt and Blencowe are on byline L3 of `PMC10713452`, and
  PRO-215's own route to the other side — the reference entry at `PMC10713452`
  L172 — is better evidence than the metadata field. LEAD 23 extends it.
- **Sheynkman long-read proteogenomics**, `PMC12047184` against `PMC8892804`:
  PRO-386.
- **Mayr 3'UTR**, `33834255` against `PMC4697748`: PRO-279.
- **Across chapters**, LEAD 27 and PRO-201 both declare the shared laboratory
  with the chapter 12 records, and PRO-205 and PRO-211 name their chapter 12
  counterparts.

### Negative declarations, each checked rather than assumed

| record | declaration | verdict |
|---|---|---|
| PRO-177 | "The two papers share no authors" (`bio_68c4bad06c08` vs `PMC7156646`) | **holds**; both bylines read, no overlap. Qualified: both affiliation blocks name the MDC Berlin (finding 4) |
| PRO-201 | "the two papers share no authors" (`PMC5836368` vs `PMC10713452`) | **holds**; both bylines read, no overlap |
| PRO-226 | "share a dataset but not authors or laboratory" | **holds**; both bylines read |
| PRO-157 | "by a group sharing no authors with it" (`PMC6114036` vs `PMC11014633`) | **holds**; both bylines read |
| PRO-362 / PRO-366 | "a different laboratory" / "an unrelated laboratory" | **holds**; both bylines read, no shared name, and the affiliation blocks are Academia Sinica Taipei (`PMC12976096` L4) against Freie Universität Berlin and the MDC (`PMC7392665` L4-L5) |
| PRO-376 | "by a laboratory unconnected with the chapter's partition" | **holds** against `PMC12047184`; see finding 10 for the undeclared Burge link |
| PRO-380 / PRO-381 | "the Ciona result in PRO-381 is an independent voice on the same side of the dispute" | **holds**; `PMC3250501` and `103512582` share no name in either matrix. `103512582` is abstract-only, so its side is metadata |
| PRO-383 | "the independent version of the chapter's own observation" | **holds**; `PMC13136898`'s only name match anywhere is the declined Shrestha one, and it shares no name with `PMC12047184` or `PMC8892804` |
| PRO-215 | "The pairing that does share no authors is PRO-030 to PRO-032 against PRO-033 to PRO-037" | **holds** on authorship: `PMC7156646` and `PMC10713452` share no name. PRO-215 already qualifies it methodologically via PRO-164 |
| PRO-178 | "by a group that authored none of the five" | true as written, **answers the wrong question**: finding 4 |
| PRO-219 | "whether these are the same authors as PRO-218 was not established from anything read" | **stale**: now established, finding 1 |
| PRO-385 | "An earlier and independent examination" (claim), "the dissenting independent voice" (note) | **fails**: finding 1 |

## Overlaps I judged to carry no consequence, and why

Stated in full, because deciding that an overlap carries nothing is what keeps
the chapter from auditing bylines for their own sake. In a field this size a
shared mid-list name is near-constant and a constant carries no information.
The test applied: does any record set the two documents side by side, as
corroboration, as a comparison, as a replication, or as a standard against a
judged project?

**Three that are not overlaps at all, resolved at the bylines.** Each was a
pair in the metadata matrix and is not one:

- `PMC13136898` / `PMC6961840`: **Ruben Shrestha** (Carnegie Institution, plant
  proteomics) against **Rajani Shrestha** (Stanford). Different people.
- `PMC4965872` / `PMC5836368`: **Xi Wang** against **Xiaojing Wang**.
- `PMC6158760` / `PMC8563012`: **Meeyeon Park** against **Madeline Park**.

These three are the reason the byline pass was worth running, and the first one
matters most, because PRO-383 presents `PMC13136898` as "the independent
version of the chapter's own observation" and the metadata match was the only
thing that could have cast doubt on it.

**Six matches I decline because no byline exists to discriminate them.**
`103512582` / `18635717` on "Roe, B. A. / Roe, B."; `119260823` / `18635717` on
"Guigo, R. / Guigó, R."; `177026896` / `18635717` on "Lee, C. Q. / Lee, C. M.",
where the middle initials differ; `18635717` / `bio_7cb3e4f0b587` on "Nguyen,
D. Y." against the byline "Daniel Nguyen", where the middle initial again
differs; `38825505` / `PMC4299517` on "Zhang, J. / Jiajing Zhang"; and
`18635717` / `PMC11014633` on "Li, G. / Guangyuan Li". In every case one side
is `18635717` or `38825505`, abstract-only, and the match is one mid-list name
in a consortium roster. **Marked as surname-plus-initial matches and nothing
more**, on the chapter 10 precedent where a reviewer correctly declined a
single-initial match on a common surname. The same goes for `18635717` /
`PMC13010147` on Kellis: byline on one side, a 174-name roster entry on the
other, and nothing in the records pairs the two documents.

**`P62847` / `P62849` on "UniProt Consortium".** Not a person. Two UniProt
entries for the human and mouse protein, curated by the same body by
definition. The live question about those records is the one notes-ch11.md
raises — whether to cite them publicly at all — and it is not an independence
question.

**`18635717` / `PMC8563012` on Kerwyn Casey Huang and Qiqing Li, and the
consortium rosters generally.** These appear only because `PMC8563012`'s byline
carries the full 162-name Tabula Sapiens roster its metadata contracts to a
token. Roster membership on a tissue atlas is not involvement in the result
either paper is cited for: `PMC8563012` is cited at PRO-063 to PRO-065 for
RPS24 splicing by tissue compartment and `18635717` at PRO-357 for gene-level
RNA-protein discordance, and nothing pairs them. This is also the chapter 10
defect's own shape — three authors of one consortium paper on other cited
papers — and here it does not reach a finding.

**`119260823` with the two consortium papers and `PMC11014633` on Frankish and
Orchard.** Annotation and curation staff appear on a great many annotation
papers; this is the near-constant the standard warns about, and no record sets
the 2007 ENCODE paper beside any of the three.

**`PMC13010147` / `PMC4298651` and `bio_dd6f4fc16e2a` / `PMC4298651` on Martin
and Vizcaíno.** Byline-confirmed and institutionally confirmed, and still
carrying nothing, because PRO-210 uses `PMC4298651` for a search-space count
that no record weighs against the ncORF peptide evidence.

**`bio_68c4bad06c08` / `bio_dd6f4fc16e2a` on Calviello and Ohler**, and
**`PMC11155197` / `PMC13010147` and `PMC11155197` / `bio_dd6f4fc16e2a` on
Thomas F Martinez.** All real and byline-confirmed on both sides. Ranked as
table lines because a 43-name consortium byline is weak evidence of a shared
interest in any particular result, and the consequential version of the
`PMC11155197` independence question is about its own data and its own prior
tool use, which is finding 4.

**`29785618` / `bio_dd6f4fc16e2a` on Ingolia; `PMC12207440` / `PMC5995920` and
`PMC12686416` / `PMC5995920` on Bin Tian; `103387344` / `PMC3045584` on Tompa
and Kalmar; `119260823` / `PMC3045584` on Hegyi; `38825505` / `PMC13010147` on
Gerstein and Rozowsky; `PMC3250501` / `PMC3847777` on Burge; `PMC4965872` /
`PMC7392665` on Wei Chen.** All real to the extent stated in finding 10, none
bearing on a sentence any record currently writes. Recorded so a later pass
that does pair any of these documents knows.

**The GSE72064 reuse between ORQAS and RiboTxAlign.** Real shared input, no
shared authors, no record pairing them.

## What I could not settle

- **Thirty of the eighty documents have no byline in this corpus**, so every
  overlap resting on them rests on the Crossref-resolved metadata field unless
  a reference entry elsewhere corroborates it. Finding 1 is now partly on
  documents (Tress on `119260823` from `PMC3045584` L138; the full list of
  `55651774` from three documents) and partly not (Valencia on `119260823`;
  `67740653`'s own byline). Finding 3 rests on metadata for the `62346183`
  half, and no document read here names its author list.
- **Whether the three preprint-versus-journal author-list differences are
  additions or corrections.** `bio_dd6f4fc16e2a` gained 21 names,
  `PMC11014633` gained 5 and lost 1, `bio_ea2f2a326e66` gained 8 between the
  text read and the Crossref record. The published bylines are not held here,
  so I cannot say whether Baranov became an author of the journal version after
  being thanked in the preprint, which is the natural reading, or whether
  Crossref is wrong. Every pair depending on one of those names is flagged
  rather than asserted.
- **Whether `62346183` and `PMC11014633` are the same laboratory** rather than
  overlapping author groups at one centre. `PMC11014633` names CCSB at
  Dana-Farber; `62346183` is abstract-only with no affiliation block. And no
  document in this corpus maps an individual author to an individual
  affiliation line or designates a corresponding author, so **every
  institutional statement in this file is about the affiliation block as a
  whole, and the "same people" step is this project's reading, not the
  document's.**
- **Whether "Rodriguez, J. M." on `67740653` is the APPRIS papers' "Rodriguez
  JM".** A surname and two initials on a common surname. Finding 2 does not
  need it and I do not assert it.
- **Whether `Spirohn, K.` and `Kerstin Spirohn-Fitzgerald` are one person.** A
  hyphenated-surname variant with the same first initial across two CCSB
  papers. Likely, not asserted, and finding 3 does not need it.
- **Whether `PMC11155197`'s five tools include any whose authors co-author
  Martinez outside the two consortium papers.** I read the five reference
  entries and the byline and found the ORFquant link only. A wider check needs
  author lists this corpus does not hold for the RibORF, Ribo-TISH and RiboCode
  papers.
- **Shared input data for the 25 abstract-only documents and the three
  bylineless preprints.** An accession grep cannot reach an abstract, so the
  negative for `62346183`, `67740653`, `119260823`, `18635717`, `177026896`,
  `39616461` and the rest is "not checkable", not "none". One loose end inside
  this: `bio_0f3300f277ba` L62 acknowledges the GTEx project, and PAQu's
  estimates (PRO-345 to PRO-350) are over 103 brains; whether that material
  overlaps `18635717` or `bio_68a8e7ff6c37` I did not establish.
- **A full pairwise affiliation matrix.** 50 documents carry an affiliation
  block, usually from L4. I read the block of every document named in a finding
  or in a negative declaration, and report institutional overlap where I found
  it. I did not compute the full matrix, because without an
  author-to-affiliation mapping a shared institution line between two
  forty-author papers is weaker evidence than a shared byline name and would
  generate exactly the noise this pass exists to reduce.
