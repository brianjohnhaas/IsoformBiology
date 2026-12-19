# Chapter 5, sections 2 and 4: the platform-figure table and the note promotions

Date 2026-12-18. Read-only on `chapters/05-long-reads.qmd` and
`research/05-long-reads.yml`; nothing in either was edited, nothing was staged
or committed, and `scripts/merge_blocks.py` was not run in any mode.

## Which "sections 2 and 4"

`research/reviews/ch05/promotions/PASS-2026-12-12.md` line 3 names its own work
list as "section 3 of `research/reviews/ch05/prose/HANDBACK.md`", and
`research/reviews/PICKUP.md`:74 names this task as "Chapter 5's section 2 and
section 4 ... Section 3's promotion pass landed as `LR-129` to `LR-146`".
So sections 2 and 4 are the numbered sections of
`research/reviews/ch05/prose/HANDBACK.md`:

- **§2** "Prose asserts more than its record (ranked)" — 30 findings.
- **§4** "Platform numbers and comparisons: tense, date, chemistry" — a 24-row
  table plus a headings paragraph.

They are not the chapter's second and fourth `##` sections. Those are
`#sec-one-molecule` and `#sec-ends-evidence`, and both were read anyway as cover
for the other reading; the sentence counts for them are reported separately at
the end.

**HANDBACK's chapter line numbers are stale.** The 2026-12-12 close read
(`research/reviews/ch05/fable-read-2026-12-12.md`) edited about 52 sites after
HANDBACK was written, and a good many of §2's and §4's findings were repaired
there. Every site below was re-located in the current chapter and judged on the
sentence as it now stands, not on the sentence HANDBACK quotes.

---

# Part 1. The platform-figure table

## What is in it, and the two counting rules

**Inclusion.** Every figure in the chapter that describes how a platform, a
chemistry or a library protocol *performs*: accuracy, per-read or per-base error,
artefact rate, read length, read or molecule completeness, throughput, reads per
cell, input requirement, duplex share, detection or recall yield, and
platform-against-platform comparisons of any of those. A figure about biology,
about the content of an annotation or spike-in catalogue, or about an algorithm
with no platform attached is excluded; the exclusions are listed after the table
with the reason for each.

**Row unit: one row per figure**, where a figure is one measured quantity or one
set of quantities reported as a single comparison in a single sentence. Where
two figures sit in one sentence they share a row; where one measurement is split
over two sentences each sentence gets its row, because the question being asked
is what each *sentence* carries.

**"Carries" is given two ways**, because the neither-count depends on it:

- **strict** — the chemistry and the date are in the same sentence as the figure;
- **loose** — an antecedent sentence in the same paragraph supplies it.

`year` is `source.year`, which is the journal issue year and is not always the
year in the bibkey: `hoque2012analysis` is 2013 and `li2025improving` is 2026.

**kind** — `P` platform or chemistry performance, `L` library-preparation or
capture-protocol performance, `M` method or pipeline performance measured on a
named platform's data. `◇` marks a row included at the margin of the inclusion
test.

**chemistry in record** names where the chemistry or platform version sits:
`claim`, `note`, `none` (no record in this book holds one), or
`unanchorable` (looked for and shown not to be in the source).

## The table

| # | chapter lines | the figure as the chapter states it | bibkey | record | year | kind | chemistry / version in the record | where | date in sentence | chem in sentence |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 32-34 | targeted PacBio sequencing resolved 41 distinct full-length isoforms from SNCA | tseng2019landscape | LR-015 | 2019 | P ◇ | none | — | no | platform only |
| 2 | 49-51 | a single uninterrupted nanopore alignment of 12.7 kb spanning 63 exons | parker2020nanopore | LR-010 | 2020 | P | none | — | no | platform only |
| 3 | 116-119 | 42.8 per cent of novel start sites had CAGE or RAMPAGE support; 79.0 per cent of end sites had PAS-seq or poly(A)-atlas support | reese2023encode4 | LR-045 | 2023 | P ◇ | none | — | **no** | **no** |
| 4 | 123-126 | more than 50 per cent of nanopore direct-cDNA read starts and more than 40 per cent of direct-RNA read starts fell outside the first exon | calvoroitberg2024challenges | LR-046 | 2024 | P | none (note: metrics may change with other protocols) | note | **no** | protocol class only |
| 5 | 127-130 | about 80 per cent of nanopore native-RNA molecules per transcript reached their 3' end, about 32 per cent the 5' end | ibrahim2021teraseq | LR-047 | 2021 | P | none (note gives HeLa poly(A)-selected ONT) | note | **no** | protocol class only |
| 6 | 132-134 | with both a cap and a ligated 5' adapter, only about 29 per cent per transcript reach the annotated 5' end | ibrahim2021teraseq | LR-048 | 2021 | L | none | — | **no** | protocol only |
| 7 | 139-141 | TeloPrime 43 per cent of reads corroborated at both ends against 34 per cent for CapTrap-seq | carbonellsala2024captrapseq | LR-049 | 2024 | L | protocols named | claim | **no** | yes |
| 8 | 142-145 | CapTrap-seq 33 per cent doubly supported spliced reads, against 24 for TeloPrime and 16 for SMARTer | carbonellsala2024captrapseq | LR-143 | 2024 | L | protocols named | claim | **no** | yes |
| 9 | 152-155 | CAGE placed 24 per cent of its reads for an average gene further from the 5' end than a tenth of the transcript's length | adiconis2018comprehensive | LR-051 | 2018 | L ◇ | method named | claim | **no** | yes |
| 10 | 182-187 | about 60 per cent of reads under conventional oligo-dT capture, about 17 per cent with a 45-thymidine chimeric capture oligo | hoque2012analysis | LR-041 | **2013** | L | oligo(dT)10-25 against CU5T45 | claim | **no** | yes |
| 11 | 188-192 | 27 of 20,972 runs of six or more genomic adenines, 0.13 per cent, had ten or more read ends just upstream | sherstnev2012direct | LR-042 | 2012 | P | **Helicos single-molecule DRS** | **note** | yes | **no** |
| 12 | 210-212 | over 25 per cent of PCR-free direct-cDNA reads, nearly 30 per cent of PCR-amplified cDNA reads, undetectable in direct RNA | schulz2021direct | LR-013 | 2021 | L | protocol classes named | claim | **no** | yes |
| 13 | 222-224 | a 117-nt intron apparently removed from about 30 per cent of transcripts, with an MMLV-derived and not an AMV-derived enzyme | houseley2010apparent | LR-053 | 2010 | L ◇ | enzyme families named | claim | **no** | yes |
| 14 | 230-232 | of 13 published human candidates, seven were in vitro artefacts | yu2014observed | LR-055 | 2014 | M ◇ | none | — | **no** | **no** |
| 15 | 237-239 | internal adapters inside 0.67 to 1.25 per cent of reads in each of five human cell lines, "whose kit that source does not name" | li2026genomic | LR-056 | 2026 | P | **unanchorable** (LR-132 second reading) | — | **no** | **disclosed absent** |
| 16 | 239-242 | those joins accounted for 63 to 85 per cent of all chimeric reads across the same five cell lines | li2026genomic | LR-057 | 2026 | P | **unanchorable** | — | **no** | **no** |
| 17 | 244-247 | 1.62 per cent of RNA002 reads against 0.33 per cent of RNA004 reads, R9.4.1 against R10.4.1 | li2026genomic | LR-132 | 2026 | P | RNA002/R9.4.1 against RNA004/R10.4.1 | claim | **no** | yes |
| 18 | 252-256 | 99.9 per cent of annotated junctions canonical against 69 per cent of 3,837 novel ones, 1,188 non-canonical | tardaguila2018sqanti | LR-020 | 2018 | P | none | — | **no** | platform only |
| 19 | 258-262 | template-switching evidence flagged 7.24 per cent of novel-splice-site transcripts against 1.98 per cent | tardaguila2018sqanti | LR-065 | 2018 | P | none | — | **no** | platform only |
| 20 | 271-274 | a quarter of the paired reads disagreed on at least one of start site, poly(A) site or a splice site | mikheenko2022sequencing | LR-060 | 2022 | P | PacBio Sequel II CCS; ONT chemistry **not in the main text and must not be supplied** | note | yes ("A 2022 study") | **no** |
| 21 | 274-277 | 41 per cent of PacBio errors and 23 per cent of nanopore errors fell inside homopolymers | mikheenko2022sequencing | LR-061 | 2022 | P | as row 20 | note | loose only | **no** |
| 22 | 279-284 | a 6 bp tolerance removed 48 per cent of disagreements and reclassified 43 per cent of nanopore and 15 per cent of PacBio mappings | mikheenko2022sequencing | LR-062 | 2022 | P | as row 20 | note | **no** | **no** |
| 23 | 284-288 | GUGU donors mis-called at 6.48 per cent of assigned read introns against 3.06 per cent at GUNNGU donors | mikheenko2022sequencing | LR-063 | 2022 | P | as row 20 | note | **no** | **no** |
| 24 | 290-294 | around 10 per cent per-read error; 80.7 per cent of mouse introns canonical, annotation 98.5, nanopore cDNA 67.7 | sessegolo2019transcriptome | LR-064 | 2019 | P | R9.4.1 flow cells, RNA001 kit, PCS108 cDNA kit, MinION Mk1b | claim (flow cell) / note (kits) | yes | partly (flow cell yes, kit no) |
| 25 | 294-296 | the same aligner given annotated coding sequences still returned only 96.4 per cent | sessegolo2019transcriptome | LR-130 | 2019 | M | as row 24 | claim/note | loose only | loose only |
| 26 | 300-304 | median read accuracy 87 per cent single-pass MinION, 94 rolling-circle consensus, 95.6 paired-strand, 98.9 PacBio Sequel CCS | volden2018improving | LR-070 | 2018 | P | 1D and 1D2 kits on one 9.5 flow cell against PacBio Sequel Iso-Seq | note | yes ("Measured in 2018") | instrument and mode, not kit or flow cell |
| 27 | 304-307 | splice-site exact-match share 80.4, 91.3 and 96.9 per cent | volden2018improving | LR-071 | 2018 | P | as row 26 | note | loose only | instrument and mode only |
| 28 | 313-316 | 99.8 per cent accurate genomic DNA reads averaging 13.5 kb, around ten passes | wenger2019accurate | LR-069 | 2019 | P | PacBio Sequel, ccs 3.0.0, genomic DNA | claim (year, protocol) / note (instrument) | yes | protocol yes, instrument no |
| 29 | 316-319 | Kinnex 45.3 million reads per library against 4.3 million for Iso-Seq; median mapped length 2,338 to 1,677 bp | paniagua2026systematic | LR-072 | 2026 | P | Kinnex against standard Iso-Seq, mouse tissue cohort | claim/note | yes ("a 2026 preprint evaluation") | protocol yes |
| 30 | 319-324 | nanopore cDNA 8.6 million reads on R9.4.1 in mouse, 50.6 million on R10.4.1 in human, against 22.5 million for Kinnex | paniagua2026systematic | LR-146 | 2026 | P | R9.4.1 and R10.4.1 | claim | loose only | yes |
| 31 | 326-328 | duplex reads 3.33 per cent of one amplicon run, on the 2022 Q20+ ligation kit with R10.4 flow cells | luo2022systematic | LR-073 | 2022 | P | SQK-LSK112 Q20+, R10.4; **SARS-CoV-2 amplicon DNA, not RNA or cDNA** | claim (kit) / **note (DNA)** | yes | yes, but the analyte is note-only |
| 32 | 330-333 | median mapped read length 2,338 bp Iso-Seq, 1,677 bp concatenation, 530 bp nanopore cDNA on R9.4.1, one mouse cohort | paniagua2026systematic | LR-066 | 2026 | P | R9.4.1; PromethION | claim / note | **no** | yes |
| 33 | 333-335 | 1,477 bp for nanopore direct RNA on Kit 14 chemistry in a cell-line cohort | paniagua2026systematic | LR-066 | 2026 | P | Kit 14; R10.4.1 cohort | claim / note | **no** | yes |
| 34 | 335-337 | transcripts under 2 kb often covered completely by one read, longer ones rarely | soneson2019comprehensive | LR-067 | 2019 | P | **ONT RNA001 native RNA, NSK007/DCS108 cDNA** | **note** | yes ("reported in 2019") | **no** |
| 35 | 342-346 | median alignment identity 90.65 per cent RNA002 with Guppy against 98.67 per cent RNA004 with Dorado, reads over 200 aligned bases | ghohabiesfahani2026assessment | LR-077 | 2026 | P | SQK-RNA002 + Guppy v6.38 against SQK-RNA004 + Dorado v1.0 | claim | yes ("2019 and 2024 kits") | yes |
| 36 | 346-349 | 30 MinION flow cells for 9.4 million aligned reads against one PromethION flow cell for 16.6 million | ghohabiesfahani2026assessment | LR-078 | 2026 | P | as row 35, plus the devices | claim | loose only | yes |
| 37 | 353-356 | median read accuracy 87 to 92 per cent on RNA001 and RNA002, deletions outnumbering mismatches and insertions | liuwei2024sequencing | LR-079 | 2024 | P | SQK-RNA001 and SQK-RNA002 | claim | **no** | yes |
| 38 | 357-359 | RNA004 93.5 per cent against RNA002 92.1 per cent on synthetic transcripts | liuwei2024sequencing | LR-080 | 2024 | P | RNA004/RNA002, Dorado 0.4.3, curlcake synthetic RNAs | claim / note | **no** | yes |
| 39 | 363-366 | rolling-circle consensus below 0.60 mean Spearman against 0.73 to 0.83 for five cDNA and direct-RNA combinations | pardopalacios2024lrgasp | LR-081 | 2024 | P | protocol classes only | claim | **no** | protocol class only |
| 40 | 375-377 | 33,984 isoforms over 10,793 genes, 52.6 per cent with an unannotated junction chain | workman2019nanopore | LR-004 | 2019 | P | **none in this record**; LR-077's note identifies this dataset as the RNA002 one | note of another record | yes ("a 2019 study") | **no** |
| 41 | 402-405 | more than 10 micrograms of total RNA to leave the 500 nanograms of mRNA a run requires | grunberger2022nanopore | LR-074 | 2022 | P | RNA002, R9.4.1, DCS109, PCB109 | claim / note | yes | yes |
| 42 | 405-408 | native RNA uniquely detected 12,047 high-confidence transcripts against 2,149 for PCR-cDNA | lane2026distinct | LR-075 | 2026 | P | **SQK-RNA004 against SQK-PCB114.24** | **note** | **no** | protocol class only |
| 43 | 410-413 | the two protocols shared only 173 differentially expressed genes, of 218 from PCR-cDNA and 899 from direct RNA | lane2026distinct | LR-076 | 2026 | P | as row 42 | **note** | **no** | protocol class only |
| 44 | 415-418 | about 98 per cent of molecules in those libraries carried tails | ibrahim2021teraseq | LR-058 | 2021 | L | none | — | **no** | **no** |
| 45 | 419-421 | in blood libraries only the ribosomal-depleted ones detected any transcript longer than 50 kb | natrajgayathri2026polya | LR-059 | 2026 | L | **short-read Illumina, and the two arms are different individuals** | **note** | **no** | **no** |
| 46 | 526-532 | with a fifth of the annotation, 30 per cent sensitivity and 50 per cent precision against 74 and 80 for assembly | kovaka2019stringtie2 | LR-118 | 2019 | M | nanopore, human chromosome 19; **measured by one method's own authors, annotation randomly subsampled** | claim (platform) / **note (provenance)** | **no** | platform only |
| 47 | 571-574 | 2,377 of 2,999, 79.2 per cent, of novel transcripts seen by both platforms | iwabuchi2026systematic | LR-122 | 2026 | M | none | — | **no** | **no** |
| 48 | 574-578 | 464 novel spliced transcripts only from short reads against 158 only from long reads | iwabuchi2026systematic | LR-123 | 2026 | M | none | — | **no** | **no** |
| 49 | 580-582 | about 7.6 million long reads in total against an average of 138.2 million short reads per sample | iwabuchi2026systematic | LR-124 | 2026 | P | none | — | **no** | **no** |
| 50 | 585-590 | a short-read assembly held 64.6 per cent of the PacBio chains; a nanopore sample and its assembly held 83.5 and 72.3 per cent of each other | wilks2020longtron | LR-126 | 2020 | M | none | — | yes ("A 2020 preprint") | platform only |
| 51 | 596-598 | 39,999 full-length isoforms against 33,762 assembled; 93.5 per cent with an open reading frame against 54.2 | hoang2017survey | LR-125 | 2017 | M | none; LR-136 gives the two library designs | — | **no** | **no** |
| 52 | 633-636 | between 13.8 and 49.5 per cent of reads matched more than one transcript across the nanopore samples examined | chen2023context | LR-084 | 2023 | P | none | — | **no** | platform only |
| 53 | 636-639 | 25.7 per cent of reads covered at least 95 per cent of their transcript; mean coverage by one read 50.4 per cent | dong2022benchmarking | LR-095 | 2022 | P | none | — | yes ("a 2022 preprint") | protocol class only |
| 54 | 696-700 | mean equivalence-class size almost identical for nanopore and Illumina; fewer nanopore reads in the largest classes | soneson2019comprehensive | LR-088 | 2019 | M | **2019 chemistry, i.e. RNA001 as LR-067's note gives it** | **note** | yes ("from 2019") | **no** |
| 55 | 700-704 | 87 per cent of error-free read proxies in single-transcript classes, about an eighth compatible with more than one | soneson2019comprehensive | LR-089, LR-139 | 2019 | M ◇ | not applicable (annotation proxies, not reads) | — | loose only | not applicable |
| 56 | 706-709 | every nanopore transcript with over-dispersion between 1 and 1.15, two-thirds of Illumina transcripts above 3.56 | dong2022benchmarking | LR-090 | 2022 | M | none | — | **no** | **no** |
| 57 | 723-725 | FAM219A mean absolute relative difference 0.7094 from 150 bp paired short reads and 0.5858 from long reads | li2025improving | LR-093 | **2026** | M | none; **the reads were simulated**, which is note-only | **note** | **no** | **no** |
| 58 | 734-737 | a short-read quantifier at 0.84 average Spearman against 0.29 to 0.78 for the long-read methods | pardopalacios2024lrgasp | LR-102 | 2024 | M | none | — | **no** | **no** |
| 59 | 741-743 | three long-read protocols agreed on the major isoform for only 67 to 69 per cent of multi-isoform genes | you2025longbench | LR-103 | 2025 | P | ONT cDNA, ONT dRNA and PacBio, in the quote not the claim | quote | **no** | **no** |
| 60 | 766-770 | reads beyond about 5 kb at depths above twenty million; concatenation raised PacBio output more than fifteenfold to about 40 million reads per run | alkhafaji2024highthroughput | LR-002 | 2024 | P | none | — | **no** | platform only |
| 61 | 781-782 | computable splicing scores for 1,416 genes from droplet data against 9,802 from plate-based full-length data | olivieri2021splicing | SCS-031 | 2021 | P | **10x droplet against Smart-seq2** | claim (ch. 8 file) | **no** | **no** |
| 62 | 787-789 | the ceiling on cells callable for either CD45 isoform below a tenth | michalik2024ideis | SCS-032 | 2024 | P | 3' gene-expression chemistry, one pool of one dataset | claim | **no** | chemistry class only |
| 63 | 790-792 | half that ceiling would need a hundred thousand reads per cell and more, against the fifteen thousand called typical | michalik2024ideis | SCS-032 | 2024 | P | as row 62 | claim | **no** | **no** |
| 64 | 794-797 | recall 71.4 per cent within 500 bases of the 3' terminus against 80.2 per cent 50 to 100 kb upstream | saferali2026framework | SCS-034 | 2026 | P | ScaleBio combinatorial indexing, airway epithelium | note (SCS-033) | **no** | chemistry class only |
| 65 | 798-799 | against the whole confident bulk junction set the same assay's recall is 14.4 per cent | saferali2026framework | SCS-034 | 2026 | P | as row 64 | note | **no** | **no** |
| 66 | 814-817 | PacBio concatenation 21,000 to 97,000 reads per cell against 142,000 to 443,000 for Illumina | zajac2025comparison | LR-029 | 2025 | P | none | — | **no** | platform only |
| 67 | 819-822 | the pipeline discarded 48 per cent of isoforms and 27 per cent of reads, biased toward longer transcripts | zajac2025comparison | LR-030 | 2025 | M | none | — | **no** | **no** |
| 68 | 825-827 | short-read analysis recovered about 30 per cent more splice junctions than either long-read platform | han2024contrasting | LR-032 | 2024 | P | none | — | **no** | **no** |
| 69 | 834-836 | 5.4 per cent of ONT reads and 51.6 per cent of PacBio reads reached the roughly 3 kb median transcript length | han2024contrasting | LR-033 | 2024 | P | none | — | **no** | platform only |
| 70 | 839-842 | about 10,000 intron-retention events for PacBio and 6,300 for Nanopore against roughly 2,400 from short reads | han2024contrasting | LR-037 | 2024 | P | none | — | **no** | platform only |

## Counts

- **70 rows, one per figure.** They sit in **62 sentences**: rows 32/33 are two
  sentences of one measurement, rows 20-23 four sentences of one study, and rows
  62/63 and 64/65 split one measurement over two sentences each.
- **Figures whose own sentence carries neither a date nor a chemistry, strict
  reading: 20.** Rows 3, 14, 16, 22, 23, 44, 45, 47, 48, 49, 51, 56, 57, 58, 59,
  61, 63, 65, 67, 68.
- **Loose reading, allowing an antecedent sentence in the same paragraph: 18.**
  Only rows 63 and 65 come off: each sits in a paragraph whose earlier sentence
  names a chemistry class ("3' gene-expression dataset" at 787-789, "a 3'-biased
  chemistry" at 794-796). Rows 22 and 23 stay on the list even though "A 2022
  study" at line 271 is two paragraphs above and "that disagreement" at 279
  chains back to it, because a date a reader has to chase across a paragraph
  break is not a date carried with the figure. Nothing else in the list has a
  paragraph antecedent supplying either.
- **A third reading, and the one the callout's own wording argues for: 29.** The
  twenty above all name neither a platform nor a chemistry. Nine further rows
  name a *platform* — PacBio, nanopore, Illumina — and nothing finer, with no
  date either: rows 1, 2, 18, 19, 52, 60, 66, 69 and 70. A platform name is not
  a chemistry, and in none of those nine does any record hold one, so if the
  callout's "where a chemistry is not named with a figure" is read as written,
  the figure count is twenty-nine. This report keeps twenty as the headline
  because it is the count a prose pass can act on, and gives twenty-nine because
  it is the count the warning is actually about.
- A further **15 rows carry a chemistry and no date**: 4, 5, 6, 7, 8, 9, 10, 12,
  13, 17, 32, 33, 37, 38, 42. On rows 4, 5, 6 and 42 what is named is a protocol
  class (direct cDNA, direct RNA, native RNA, PCR-cDNA) rather than a kit, which
  is a chemistry only in the loosest sense. **7 carry a date and no chemistry**:
  11, 20, 34, 40, 50, 53, 54.
- **Only 12 of the 70 carry both** in the same sentence: rows 24, 26, 28, 29, 31,
  35, 41, plus 7, 8, 10, 13 and 17 if a named library protocol or capture
  reagent counts as the chemistry. Rows 25, 27, 30 and 36 add a paragraph
  antecedent.

**So the previous reading's "eight" does not reproduce, and it is not close.**
The nearest thing to eight in the earlier material is the seven rows of
HANDBACK §4 whose date/chemistry column reads "none" and which sit inside
`#sec-platforms`. Counted over the whole chapter and against the current prose,
the number is twenty under the strict rule and eighteen under the loose one.
Three things moved it: the 2026-12-12 close read added a date or a chemistry at
about a dozen of §4's sites, which cuts the count; this table covers the whole
chapter rather than §4's 24 rows, which raises it a long way; and §4 counted a
block of lines where this table counts a figure.

**The distinction that matters more than the count.** Of the 20 strict-neither
rows, **3 are plain prose defects** — rows 45, 57 and 61, where a claim in this
book holds the scope or the chemistry the sentence lacks. **Two more are
rule-bound**: rows 22 and 23 have the PacBio half of their chemistry in
`LR-060`'s note, while that same note forbids supplying the nanopore half,
because the ONT flow-cell generation is not in the paper's main text. The
remaining **15 have no chemistry in any record of this book**, so the chapter
cannot name one. Rows 15 and 16 are the strongest case: `LR-132`'s second
reading establishes that the kit behind the 0.67 to 1.25 per cent figure
**cannot be anchored from that paper at all**, and the chapter already says so
in its own voice at line 238. Rows 34, 42 and 54 are not in the twenty — each
carries one of the two — but each is a promotion Part 2 writes anyway, because
what they carry is in the prose and what they lack is in a note.

**Where the callout's warning holds and where it does not.** The warning's second
half — "where a chemistry is not named with a figure the figure should not be
read as current" — is sound as an instruction and is met by the chapter at
`#sec-platforms`, which is the section that names most chemistries. It is not
met in `#sec-direct-rna` (rows 42-45), in `#sec-sc-chemistry` (rows 61-65) or in
`#sec-longread-cost` (rows 66-70), where fourteen figures run with neither a
chemistry nor a date and four of them are 2025 or 2026 sources that a reader
would reasonably take as current. The warning's first clause, that the figures
were "measured on a range of chemistries and in different years, several of them
since superseded", is true and is checkable from this table: the chemistries
named run from Helicos DRS and ONT RNA001 through R9.4.1, R9.5, R10.4, R10.4.1,
Kit 14 and RNA004, and the source years run 2010 to 2026.

## Excluded, with the reason

| chapter lines | figure | why it is not a platform figure |
|---|---|---|
| 56-57 | 6,825 of 11,350 multi-exon genes with a coupled pair | biology measured with the platform, not the platform |
| 60-64 | the *orb* promoter deletion | biology |
| 75-78, 85-88 | GENCODE v40 start and end counts, 89.8 per cent of genes | content of an annotation |
| 170-179 | the ENCODE4 internal-priming filter thresholds | a filter setting, not a measured performance |
| 196-199 | 5,392 mouse poly(A) sites, 7.6 per cent, in A-rich sequence | a property of the genome |
| 218-219 | sites carrying only three to five adenines | a sequence property |
| 337-340 | SIRV and ERCC shorter than 2.5 kb, 17 per cent of Ensembl longer | content of two catalogues; included as the *reason* a read-length figure cannot be settled, which is row 32's business |
| 381-383 | DDX5 tail lengths 327 against 125 nt | biology |
| 456-462, 714-721 | rank deficiency below 600 bp, the condition number | a property of a matrix, no platform attached |
| 483-485 | Trinity recovery across 77 fission yeast gene families | assembler performance with no platform comparison |
| 497-500 | the ten-base-pair collapsing tolerance | a rule, not a measurement |
| 659-663 | 5,469 of 21,456 reads excluded at mapping quality 1 | a tool's filter; see §2 entry B7 for its own problem |
| 671-673, 675-681 | artificial isoforms given non-zero estimates; the three-read floor | thresholds and their effect on a catalogue |
| 748-762 | 228 autosomal genes, 69 of 12,623 X-linked reads | biology read with phasing |
| 848-870 | 0.67 per cent of variants, 2,029 isoforms, 17,119 QTLs | downstream biology |

---

# Part 2. Promotions for sections 2 and 4

## How the sites were read

§2's 30 findings and §4's 24 rows and headings paragraph point at 54 sites.
Re-located in the current chapter they cover 342 lines and **197 sentences**,
which were read one by one against the records: 109 sentences at §2's sites,
148 at §4's, the two sets overlapping at eleven sites. The chapter's own second
and fourth `##` sections, read as cover for the other reading of the brief, add
10 and 29 sentences; neither produced a promotion that the HANDBACK reading had
not already produced, and `#sec-ends-evidence` is where four of §4's rows live
in any case.

Findings are sorted the way `research/SCHEMA.md`:44-73 requires, and only kind 1
gets a record. Two tiers, because they are different defects:

- **Tier A** — the chapter sentence *states* something only a `note` or a `lead`
  holds. This is the literal brief.
- **Tier B** — the chapter prints a figure and *omits* a qualifier that only a
  note holds, which is the shape section 3's pass promoted (LR-056 → LR-132,
  LR-075 → LR-134, LR-058 → LR-133). A sentence that drops a scope the record
  keeps is not licensed by the record either.

Records are in
`research/reviews/ch05/records/BLOCK-s2s4-2026-12-18.yml`: **13 new records,
`LR-147` to `LR-159`, and 15 note patches.** Nothing in
`research/05-long-reads.yml` or `chapters/05-long-reads.qmd` was edited, and
`scripts/merge_blocks.py` was not run in any mode, including `--dry-run`.

## Tier A — the sentence states what only a note holds

**A1. `:192-193` — the platform of the Arabidopsis internal-priming figure.
New record `LR-147`. Patch on `LR-042`.**
Chapter: "Neither measurement is nanopore direct RNA, and no long-read
internal-priming rate appears in this book's corpus."
The Hoque half of that is claim-backed: `LR-041` names a mouse 3'-end
sequencing study and an oligo(dT) capture. The Arabidopsis half is not.
`LR-042`'s claim says only "sequenced without reverse transcription or oligo-dT
priming"; the platform lives in its note — "This is Helicos single-molecule
direct RNA sequencing, not nanopore direct RNA sequencing." `LR-147` puts it on
`PMC3533403` L11 and L49, where the authors describe the native strand as the
template, the read as images of labelled nucleotides, the procedure as true
single-molecule sequencing, and the aligner as that vendor's own with an error
model written for it. The note's second half, that the two platforms must not be
conflated in prose, is kind 2 and stays a note. The clause about this book's
corpus is a corpus statement, sanctioned by `research/AGENT-BRIEFS.md`:656.

**A2. `:526-529` — whose measurement the annotation-withholding result is.
New record `LR-158`. Patch on `LR-118`.**
Chapter: "One assembler's own authors measured it on nanopore data from a single
human chromosome with the annotation randomly subsampled."
Every load-bearing word of that is `LR-118`'s note — "the measurement was made
by StringTie2's authors on human chromosome 19 nanopore data with the annotation
randomly subsampled from 1 to 100 per cent, so the comparison is not independent
and the prose must say whose it is". The claim gives only "with only a fifth of
one chromosome's annotation supplied". `LR-158` anchors the provenance on
`PMC6912988` L18, where the authors present the assembler as their own, and L39,
where they state the design and the subsampling range. It shares L39 with
`LR-118` and quotes the design span, not the figures.

**A3. `:532-533` — the same note's second half. Checked, NOT promoted (kind 3).**
Chapter: "What that establishes is the shape of a dependence rather than a
ranking of the two approaches."
`LR-118`'s note says exactly this, and it is the project's own reading: L39
closes by drawing the ranking conclusion itself, in the authors' favour. So it
can never be a claim. The chapter already states it in its own voice with no
citation attached, which is the right handling; `LR-158` makes the sentence
before it citable, which is what the paragraph needed.

**A4. `:782-784` — the matched-pair hedge in `#sec-sc-chemistry`. NOT promoted;
half unanchorable, half already a claim, and the record is in another file.**
Chapter: "The source names the individual behind the droplet count and says
nothing about whose cells gave the other, so the two are not a matched pair."
The positive half is already `SCS-031`'s claim, which says "Droplet 10x data
from the first of two human individuals". The negative half is an absence in a
source, and an absence cannot be anchored — the ruling `LR-139` was written
under. `SCS-031` lives in `research/08-singlecell-spatial.yml`, so a record for
it could not go in a chapter 5 block in any case. **Owed to chapter 8, not
written here.**

**A5. `:349-351` — "a generational comparison rather than a chemistry
experiment". Checked, NOT promoted.**
The wording is `LR-078`'s note. The three things that change are claim-backed
twice over: `LR-078`'s claim names the devices and the kit generations and
`LR-077`'s claim names both basecallers, on the same bibkey. What remains is the
inference drawn from them, which the chapter may own in its own voice and
already does. HANDBACK calls this the best-handled block in the section and that
still holds.

**A6. `:359-361` — "not the same measurement, being different RNA and a different
metric". Checked, NOT promoted.**
`LR-080`'s note records the conflict. Both differences are claim-backed across
two records on the same bibkey: `LR-080` says "on synthetic transcripts" and
`LR-077` says "on the same cell line's RNA" with "median alignment identity …
counting only reads with at least 200 aligned bases". The refusal to reconcile
them is the book's own and is stated as such.

**A7. `:580-583`, `:810-812`, `:828-832`, `:415-419`, `:367-370`, `:142-145`,
`:134-137`, `:408-410`, `:500-501`, `:730-732`. Checked, all claim-backed.**
Ten sentences that read like note material and are not: each restates a claim,
or rests on one of section 3's own promotions (`LR-131`, `LR-133`, `LR-134`,
`LR-141`, `LR-143`, `LR-144`, `LR-145`, `LR-136`), or is a sanctioned statement
about this book's corpus.

## Tier B — the sentence drops a scope that only a note holds

**B1. `:326-328` — what the duplex figure was measured on. New record `LR-148`.
Patch on `LR-073`.**
Chapter: "On the 2022 Q20+ ligation kit with R10.4 flow cells, duplex reads made
up 3.33 per cent of one amplicon run."
It sits as the last paragraph of a run of RNA accuracy figures and names no
analyte. `LR-073`'s note: "This is SARS-CoV-2 amplicon DNA on the SQK-LSK112
Q20+ kit with R10.4 flow cells (L40, L49), not RNA or cDNA." L49 is a table row,
which SCHEMA forbids as a sole anchor, so `LR-148` rests on `PMC9612837` L36 —
the methods paragraph stating the reverse transcription, the multiplex PCR
across the viral genome and the double-stranded quantification — plus L40.
`LR-148` also narrows the note: the material is PCR product derived from cDNA,
so "not cDNA" is loose; what the chapter needs is that no transcript library is
involved.

**B2. `:419-421` — the design of the ribodepletion comparison. New record
`LR-149`. Patch on `LR-059`. A note that is wrong.**
Chapter: "Depleting ribosomal RNA instead changes which transcripts exist in the
data: in blood libraries only the ribosomal-depleted ones detected any
transcript longer than 50 kb."
`LR-059`'s note says "Short-read Illumina libraries, not long reads, and the two
enrichment arms are different individuals rather than split samples." **The
second half is false of the arm this record reports.** `PMC13339413` L40 says the
independent-cohort design is the skeletal-muscle one and that in the blood
dataset "both library enrichment techniques were generated from aliquots of the
same pooled RNA source". `LR-149` states the blood design correctly and names
the muscle side as the one with separate cohorts.
The **platform** half was checked and **not promoted**: it is already a claim,
`TECH-275` in `research/04-technology-arc.yml`, whose claim calls them blood
libraries and a short-read library on L24, L46 and L48 of the same paper with
the same bibkey. This is the `LR-102`/`CAT-491` shape, and the fix is a prose
fix, not a record.

**B3. `:601-605` — the depth result is a simulation result. New record `LR-150`.
Patch on `LR-128`.**
Chapter: "In a 2024 assessment, sequencing more deeply did not make long-read
identification more precise."
`LR-128`'s note: "The depth result is from simulated reads at 10, 25, 40, 55 and
70-fold coverage under six error models (L43, L46), not from real libraries."
`LR-150` puts the three replicates, the six error models and all five simulated
coverages on `PMC11087464` L43, in the authors' own words.

**B4. `:723-727` — the FAM219A figures are simulated. New record `LR-151`.
Patch on `LR-093`.**
Chapter: "Residual error is measurable on a named gene. FAM219A had a mean
absolute relative difference of 0.7094 when quantified from 150 base-pair paired
short reads and 0.5858 from long reads alone."
`LR-093`'s note opens "Simulated reads with GENCODE annotation." `LR-151`
anchors that on `PMC12346831` L36, whose FAM219A sentence itself points at the
paper's simulation methods, and L118, the methods section naming the authors'
own simulator, why they wrote one, and the twenty-two read sets it produced. The
note's other half, that the error measure's definition was not read and the two
values may be compared only with each other, is kind 2 and stays a note.

**B5. `:335-337` and `:696-700` — the chemistry behind two 2019 figures. New
record `LR-152`. Patches on `LR-067` and `LR-088`.**
Chapter: "In nanopore native-RNA libraries reported in 2019, transcripts under 2
kb were often covered completely by one read while longer ones rarely were" and
"In one early head-to-head test, from 2019, the mean number of transcripts in
the equivalence class a read fell into was almost identical for nanopore and for
Illumina reads."
Both carry a year and no chemistry, in a chapter whose callout promises one.
`LR-067`'s note holds it — "ONT RNA001 native RNA and NSK007/DCS108 cDNA
workflows, 2019" — and `LR-088`'s says only "2019 nanopore chemistry".
`LR-152` puts the three kits, the PCR-free preparation, the poly(A) selection,
the fifteen libraries and the flow cells on `PMC6668388` L58, **and corrects both
notes**: L58 says R9.4 flow cells, not R9.4.1.

**B6. `:405-413` — the kits behind the native-RNA against PCR-cDNA comparison.
New record `LR-153`. Patch on `LR-075`.**
Chapter: "native-RNA sequencing uniquely detected 12,047 high-confidence
transcripts against 2,149 for PCR-cDNA", and the differentially expressed gene
counts that follow it.
Both sentences name protocol classes, no kit and no year, and both are 2026
sources a reader would take as current. `LR-075`'s note holds the chemistry —
"SQK-RNA004 direct RNA against the SQK-PCB114.24 PCR-cDNA kit, 2026". `LR-153`
puts both kits, both flow cells and the basecaller on `PMC13647511` L64 and L66,
the two lines the note already cites for the input amounts. `LR-076` is served
by the same record and was not patched separately, its note deferring to
`LR-075`'s.

**B7. `:300-307` — the chemistry behind the 2018 accuracy series. New record
`LR-154`. Patches on `LR-070` and `LR-071`.**
Chapter: "Measured in 2018 on one synthetic cDNA pool, median read accuracy ran
from 87 per cent for single-pass nanopore MinION reads to 98.9 per cent for
PacBio Sequel circular consensus", and the splice-site precision figures after
it.
Instrument, mode and year are there; the chemistry is in `LR-070`'s note — the
1D sample prep kit on one 9.5 flow cell, the 1D2 kit for the paired-strand run,
the rapid kit on four more. `LR-154` puts it on `PMC6166824` L66 and L22, and
**corrects the note on one name**: L66 writes the rapid kit as RAD4, not RAD004.
The note's yield figures were not promoted, the chapter making no use of them.

**B8. `:290-294` — the kits behind the junction-recovery figures. New record
`LR-155`. Patch on `LR-064`.**
Chapter: "With around 10 per cent per-read error on nanopore R9.4.1 native RNA
in a 2019 study, spliced alignment recovered 80.7 per cent of mouse introns as
canonical."
The flow cell and the year are in the prose; the kits are in `LR-064`'s note.
`LR-155` puts the device, both kits and both basecaller versions on `PMC6797730`
L120, and adds a third protocol on R9.5 flow cells that the note omits.

**B9. `:333-335` — how much evidence the direct-RNA read-length figure has. New
record `LR-156`. Patch on `LR-066`.**
Chapter: "The same evaluation gives 1,477 bp for nanopore direct RNA on Kit 14
chemistry in a cell-line cohort."
It is printed as one of four read lengths of equal weight. `LR-066`'s note:
"The direct-RNA figure rests on a single Kit 14 dataset, which the authors flag
as a limitation of their own evaluation (L45), so it is the weakest of the four
numbers." `LR-156` puts that limitation on `bio_fc171bff3556` L45 in the
authors' own words, together with the two limitations they list beside it.

**B10. `:741-743` — the comparator the source reverses. New record `LR-157`.
Patch on `LR-103`.**
Chapter: "And across three long-read protocols run on the same eight cell lines,
the protocols picked the same major isoform for only 67 to 69 per cent of
multi-isoform genes", under "Two benchmarks keep the practical claim modest."
`LR-103`'s note: "The same line reports short-read results as more divergent
still, and a mean overlap of only 32.8 per cent between protocols for
differential transcript usage calls in human genes." As printed the figure
carries a comparative sense the source reverses. `LR-157` puts both on
`bio_a4290325739b` L22, sharing the anchor with `LR-103`, and **narrows the note
twice**: the short-read comparison is reported without a figure, as a
supplementary pointer, and the 32.8 per cent is the overlap across all four
protocols the paper compares, not between the three long-read ones.

**B11. `:489-494` — whose argument the under-reporting claim is. New record
`LR-159`. Patch on `LR-115`.**
Chapter: "The obvious long-read procedure is to collapse reads sharing an intron
chain and call each group an isoform. It under-reports, because the premise that
a long read is a whole molecule often fails."
Stated as fact. `LR-115`'s note: "Argued by the authors of Scallop-LR, a
long-read adaptation of the assembler in MTH-003 and MTH-004, so the framing
favours assembly." `LR-159` anchors the authorship and the margins they report
over the collapsing pipeline on `bio_2bf435c36c09` L18 and L20.

**B12. `:658-660` — the secondhand mapping-quality figure. Checked, NOT
promoted.**
Chapter: "One long-read isoform pipeline instead adopted a minimum mapping
quality of one, which in its own spike-in benchmark excluded 5,469 of 21,456
reads."
`LR-085`'s note warns that the figure is this preprint's account of the FLAIR
authors' own SIRV benchmark. Opening `bio_92d1de4e4802` L3 shows the line itself
says so, and `LR-085`'s claim already says "in that pipeline's own spike-in
benchmark", so the chapter's "its own" is claim-backed and points the right way.
The note's instruction to check the original before quoting the number as
FLAIR's is advice to a later pass, not a fact about any paper.

**B13. Three more note-only qualifiers checked and not promoted**, because no
current sentence rests on or omits them in a way that changes what it says:
`LR-047`'s fallback to about 61 and 26 per cent on the generic annotation (the
chapter carries the re-annotation qualifier the note cares about);
`LR-060`'s rule against attaching an ONT chemistry generation to the Mikheenko
figures (kind 2, and the chapter obeys it); and `LR-056`'s chemistry, which
`LR-132`'s second reading proves **cannot be anchored** from that paper — the
chapter already discloses the absence in its own voice at line 238.

## Not a promotion, and still open

Six §2 findings are prose defects that no record can fix. They are listed here
because this pass read the sentences and they are unchanged:

- `:506-509` "corrects reads only half of the way to their cluster's consensus".
  `LR-113` says half of the *columns* that look erroneous. Half the columns is
  not half the way.
- `:284-288` "against 3.06 per cent at the far commoner GUNNGU donors" still
  drops `LR-063`'s "for the four-base offset", so 3.06 reads as the two-base
  rate at those donors.
- `:71-72` and `:612-613` still call the three parts of a transcript
  "independent", where `LR-001` and `LR-022` support separately variable and
  `#sec-one-molecule` measures dependence.
- `:596-599` still has "From the same sugarcane experiment" and "The two
  datasets were not matched" in one paragraph. `LR-136` now licenses the hedge;
  the two sentences still cannot both stand as written.
- `:803-804` "`@sec-isoform-only` has the share of isoform variation that
  gene-level counting cannot explain" promises a single quantity the target
  section declines to pick.
- `#sec-platforms`'s own heading, "Platform comparisons, dated where the records
  allow", is now accurate to the section. The three sections downstream of it
  (`#sec-direct-rna`, `#sec-sc-chemistry`, `#sec-longread-cost`) make no such
  promise and carry fourteen of the twenty undated, unchemistried figures in
  Part 1's table.

## Gates, run on the block file only

| gate | result |
|---|---|
| `verify_claims.py` | 13 claims checked, **0 problems**; 15 note-only patches skipped |
| `check_claim_echo.py --n 8` | **0** |
| `check_claim_echo.py --n 7` | **0** |
| `check_claim_echo.py --n 6` | **0** |
| `check_claim_digits.py` | 10 claims with a number; **2 hits, both tokeniser artifacts, proven** |
| `merge_blocks.py` | **not run**, in any mode, on instruction |

The two digit hits are `LR-153` ("10.4") and `LR-155` ("10", "2.1", "2.3",
"9.4"). The gate's token pattern is `\d[\d,]*(?:\.\d+)?`, which stops at one
decimal point, so a three-part version string splits: "R10.4.1" yields "10.4",
and the boundary test in `present()` then rejects "10.4" on the line because
there it is followed by another digit group. The full strings are on the cited
lines — `10.4.1` on `PMC13647511` L64, and `9.4.1`, `9.5`, `2.1.10`, `2.3.5` and
`108` on `PMC6797730` L120, each verified by re-tokenising the dumped line.
Section 3's pass reported the same artifact on two of its own records.

## Counts

- **Platform figures tabulated: 70**, in 62 sentences.
- **Carrying neither a date nor a chemistry: 20** under the strict rule (the
  figure's own sentence), **18** under the loose one (a paragraph antecedent
  allowed), and **29** if a bare platform name is not counted as a chemistry,
  which is how the callout's own wording reads. Not eight under any of the
  three. Three of the twenty are prose defects, the scope or the chemistry being
  available in a claim; two are rule-bound by `LR-060`'s note; fifteen have no
  chemistry in any record of this book.
- **Sentences read in sections 2 and 4: 197** (109 at §2's sites, 148 at §4's,
  overlapping at eleven sites), plus 39 in the chapter's own second and fourth
  `##` sections.
- **Records written: 13** new (`LR-147` to `LR-159`) and **15** note patches, in
  `research/reviews/ch05/records/BLOCK-s2s4-2026-12-18.yml`.
- **Findings checked and deliberately not promoted: 9.** `LR-118`'s
  shape-not-ranking and `LR-078`'s generational reading, both kind 3;
  `SCS-031`'s matched-pair hedge, whose positive half is already its own claim,
  whose negative half is an absence in a source, and whose file is chapter 8's;
  `LR-080`'s conflict reading, claim-backed across two records on one bibkey;
  the short-read platform of `natrajgayathri2026polya`, already `TECH-275` in
  `research/04-technology-arc.yml`; `LR-085`'s secondhand warning, whose fact is
  already in its own claim; `LR-047`'s generic-annotation fallback, which no
  current sentence needs; `LR-060`'s rule against attaching an ONT generation,
  kind 2; and `LR-056`'s kit, which cannot be anchored.
- **Notes found wrong or loose: four.** `LR-059` states the blood arm's design
  backwards; `LR-067` and `LR-088` give R9.4.1 where the methods say R9.4;
  `LR-070` writes RAD004 where the methods write RAD4; `LR-103` calls 32.8 per
  cent an overlap between protocols without saying it spans all four.
