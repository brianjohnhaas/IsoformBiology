<!-- Saved by the orchestrator: the harness refused this agent's own write of a
findings file, so the text below is its hand-back copied verbatim rather than
transcribed. Its evidence standard, stated in its own first section, is snippet
strength from search matches and NOT whole-line reads — unlike the chapter 2
coverage report, whose agent read thirteen documents whole. Nothing here may
become a claim until its lines are read whole. -->

# Independent coverage review — chapter 3

**`REPORT.md` was not written: the harness blocks subagents from writing report/findings files ("Subagents should return findings as text"). The full report is below. `OUTLINE.md` *was* written and is durable on disk.**

Phase 1 outline: `/home/unix/bhaas/GITHUB/MDL/IsoformBiology/research/reviews/ch03/coverage/OUTLINE.md`, sha256 `2913c050e0232fc513369dcf8a3440ba6ffb79add30f06ac18a280f434c64668`, written 2026-12-05 13:46:22 −0500, 8,554 words, not revised since. Written before opening `chapters/03-plants-fungi-other.qmd`, `research/03-plants-fungi-other.yml`, `ALLOCATION.md`, `AGENT-BRIEFS.md`, `research/drafts/`, `_book/`, chapters 1–2 or `CAT-540`–`CAT-576`, and before any repo-wide grep.

**Evidence standard, stated up front.** Every corpus document I cite below was located by `paperclip search` and I read the matched passage the search returned. I did **not** dump any `content.lines` whole. So characterisations are at snippet strength, not full-read strength, and several (Grau-Bové's bilaterian timing, Martín's stress-versus-tissue finding, Nomura's splicing code) rest partly on the search tool's generated summary line. Any of these becoming a claim needs the lines read whole first. The 31 search transcripts are in the session scratchpad (`.../scratchpad/ch03cov/s01_*.txt`–`s31_*.txt`), which will not persist.

---

## 1. The count, redone. It does not hold, and it is wrong in the other direction.

**The reported count was fungi ≈25, yeast ≈24, plants 14, protists 3, algae 3, read off topic strings. The conclusion drawn from it — that the chapter's non-animal coverage is mostly fungal — is the reverse of what the records say. This is a plant chapter.**

Multi-label on topic strings alone reproduces the shape of the original scan (fungal words lead, plant words second) and shows why it misleads: **169 of 261 topic strings carry no taxon word at all.** Plant records are stringed as "Clock gene isoforms with a measured timing phenotype", "Isoform control of hormone signalling", "Disease resistance requiring alternative splicing", "Whether COOLAIR is needed for vernalisation" — no "plant", no species name. Fungal records *are* stringed "fungal" and "yeast" because the fungal sections are about the taxon rather than about a gene. The scan measured a naming convention.

**Method.** I parsed the YAML and classified on claim text + topic + source title + note, with word-boundary regexes and genus names, one primary organism per record (argmax over organism buckets; animals and cross-eukaryote as fallbacks). All 13 records that fell through were read by hand and assigned: ten plant (COOLAIR ×4, CCA1, HAB1, CPK28, RPS4 ×2, flax *M*), one budding yeast (PFO-229, spliceosome competition), two cross-species (PFO-323/324, the Chen coverage correction).

| Primary subject | Records | Share |
|---|---|---|
| **Land plants** | **149** | **57.1%** |
| **Fungi, all buckets** | **68** | **26.1%** |
| — comparative/multi-species fungal + filamentous | 40 | |
| — budding yeast / *Candida* / *Yarrowia* | 12 | |
| — basidiomycetes (*Cryptococcus* and relatives) | 12 | |
| — fission yeast | 4 | |
| — microsporidia | 0 | |
| **Everything else** | **38** | **14.6%** |
| — apicomplexans | 16 | |
| — kinetoplastids | 8 | |
| — ciliates | 5 | |
| — *Giardia* / *Trichomonas* | 2 | |
| — amoebozoa (*Dictyostelium*, *Entamoeba*) | 2 | |
| — diatoms | 2 | |
| — green algae (*Chlamydomonas*) | 1 | |
| — red algae (*Galdieria*) | 1 | |
| — oomycetes | 1 | |
| — euglenids, dinoflagellates, unicellular holozoans, nucleomorphs, brown algae, Rhizaria | **0** | |
| Cross-eukaryote / method only | 4 | 1.5% |
| Animal comparator only | 2 | 0.8% |

Leads separately: 34 plant, 24 fungal, 10 budding yeast, 8 apicomplexan, 6 fission yeast, 2 kinetoplastid, 2 ciliate, 1 green algal, 1 diplomonad, 1 microsporidian, 18 with no taxon.

**I validated the classification independently** by mapping each record's `source.bibkey` to the `##` section of the chapter where that bibkey is cited. The agreement is near-total: land-plant records → Plants section 134/149; the four fungal buckets → Fungi 65/68; apicomplexan/kinetoplastid/ciliate/diplomonad/amoebozoan/diatom records → Protists 35/37. Only **one** record in the whole file has a bibkey the chapter never cites. A `###`-level cross-tab also answers the obvious objection to the fungal sub-split: the 12 budding-yeast records are cited exactly where you would expect (6 in "Two loci where the choice has a consequence", 3 in "Budding yeast is the exception", 3 in "Infection, symbiosis"), and the 40-record "comparative/filamentous" bucket is dominated by the Grützmann and Sieber multi-species surveys, which are correctly generic rather than misfiled. The sub-split holds.

**Prose words, the better measure of room given** (citation keys excluded; total 13,099):

| Block | Words | Share |
|---|---|---|
| Opening (prevalence and assay framing) | 753 | 5.7% |
| **Plants** | **6,203** | **47.4%** |
| **Fungi** | **3,173** | **24.2%** |
| **Protists and parasites** | **2,277** | **17.4%** |
| Whether any of this tracks complexity | 693 | 5.3% |

Inside "Protists and parasites", measured span by span: *Plasmodium* 646, trypanosomes 457, "supergroups with nothing to report" 376, ciliates 283, *Toxoplasma* SR2 + *Entamoeba* 265, oomycete 199, section head 51. Plus 69 words of *Chlamydomonas* in the trend section. So apicomplexans ≈850 words (36% of the block) and kinetoplastids 457 (19%); the 376-word closing section covers Amoebozoa, *Giardia*, *Trichomonas*, diatoms and *Galdieria* between them, at roughly 70–130 words each.

**What survives of the original claim is its second half, not its first.** "The rest of eukaryotic diversity at single digits" is right at the lineage level — kinetoplastids 8, ciliates 5, everything below at 1–2, with apicomplexans at 16 the one exception. What is wrong is the subject: the chapter is 57% plant by records and 47% plant by words, fungi at roughly half that, and all the rest of eukaryotic life at a seventh.

Organism mentions make the shape concrete: Arabidopsis 16, tobacco/*Nicotiana* 11, rice 10, flax 6, tomato 5; *Toxoplasma* 9, *Plasmodium* 7, *Paramecium* 5; *Trypanosoma*, *Leishmania*, *Oxytricha*, *Giardia*, *Trichomonas*, *Entamoeba*, *Dictyostelium* 1 each; and **zero** for *Euglena*, dinoflagellates, *Symbiodinium*, *Capsaspora*, choanoflagellates, microsporidia, nucleomorphs, *Volvox*, *Cyanidioschyzon*, mosses, ferns and gymnosperms.

---

## 2. What my outline has that the chapter does not, ranked by cost

Ranked by how much a general statement elsewhere in the book is left unsupported. I checked all 82 leads before ranking; three of these are known-and-parked rather than unseen, which changes what the fix costs, not whether it is a gap.

### 2.1 Intron definition versus exon definition as the mechanism behind the chapter's own headline fact. Highest cost. Nobody looked — and the researcher said so, with the line numbers.

`#sec-class-balance` (lines 121–128) states that intron retention is the commonest plant event and cassette exons predominate in animals, sourced to a fungal survey's *introduction* citing earlier work. It is a bare observation. The mechanism — short introns recognised across the intron, failing by retention; long introns recognised across the exon, failing by skipping — is what turns it from a taxonomic curiosity into the organising fact of the chapter. Without it a reader cannot tell whether a non-animal isoform catalogue reflects biology or architecture, and the chapter's excellent insistence that a number is a property of its assay has no structural companion.

Lead 78, read whole:

> Not opened, and the best remaining candidate for a uniform cross-kingdom reanalysis: McGuire, Pearson, Neafsey and Galagan 2008, "Cross-kingdom patterns of alternative splicing and splice recognition", Genome Biology, corpus doc_id PMC2397502. It surveys 42 eukaryotes by one method; L8 gives the intron-density framing … and L157 and L209 define its cassette-exon fraction and relate it to the proportion of introns longer than 200 base pairs across animals, fungi, plants and protists with an R-squared of 0.73. That long-intron-to-exon-skipping relationship would give the chapter a mechanistic reason for the intron-retention-versus-exon-skipping contrast rather than a bare observation. I read only those three lines and wrote no claim from them.
> **why:** It would convert the chapter's event-type contrast from a list of percentages into an explanation, and it is a single uniform method across all four groups the chapter covers.

That assessment is right. `PMC2397502` is held as full text; its matched passage states that exon definition is commonest in animals, intron definition dominates in fungi and protists, and nearly all species use both. Two companions the lead does not name, both held, **neither in any research file in this project**: `PMC6142364` (Grau-Bové, Ruiz-Trillo, Irimia, *Genome Biology* 2018 — exon-skipping-rich transcriptomes driven by gene architecture, a pan-eukaryotic exon-skipping "soft code", the rise placed in bilaterians) and `PMC8997360` (Gnan et al., *Paramecium* — states the contrast directly at a 25-nt mean intron length, the edge case the framework must clear).

Chapters 1 and 11 *do* discuss intron and exon definition (`grep` hits in `chapters/01-foundations.qmd` plus three research files), so this is not absent from the book — it is absent from the chapter that needs it most, and never cross-referenced. That makes the fix cheaper than the gap looks.

### 2.2 No conceptual spine: a taxon tour, not an argument about what an isoform is. Highest cost; an organisation problem rather than a research one.

The chapter runs Plants → Fungi → Protists and parasites → trend. My outline is organised by which assumption about isoforms each lineage breaks, because outside the animals is the only place the book's working definition can be tested instead of assumed. Four assumptions; the chapter's record:

1. *An isoform is made by choosing exons.* Stated as fact, mechanism missing (2.1).
2. *An isoform's 5′ end is its own promoter's output.* **Done well for trypanosomes** (457 words, with the 1994 mutagenesis primary doing the work rather than the 2026 preprint). Never generalised, so it reads as a trypanosome quirk (2.4).
3. *An isoform is a thing a locus makes.* **Entirely absent** (2.3).
4. *More isoforms means more regulation.* **The best thing in the chapter** — see 4.7.

One of four done excellently, one well but not generalised, one without mechanism, one missing.

### 2.3 Isoforms made before transcription: ciliate gene scrambling, and trans-splicing between two loci. High cost.

**Ciliate alternative DNA processing.** *Oxytricha* and relatives assemble somatic chromosomes from scrambled germline segments, and the same segment can be processed into more than one somatic product; the authors themselves call it analogous to alternative splicing. The chapter mentions *Oxytricha* exactly once, for introns per gene. Sources, all located, **none in any research file**: `PMC3558436` (Swart et al. — "alternative processing"/"alternative fragmentation" named as analogous to alternative splicing, and rarer in *Paramecium*); `PMC4684698` (Chen, Jung, Beh, Eddy, Landweber — combinatorial DNA rearrangement creating new genes); `PMC5760741` (*Chilodonella uncinata*, alternative processing of one germline locus into two distinct somatic sequences, ~31% of genes scrambled); `PMC6767857` (four divergent β-tubulin genes from alternative processing of three scrambled loci — the concrete case); `PMC9797194`, `PMC10901763` for extent. Lead 11 names *Oxytricha* only for introns per gene, so the scrambling literature was not looked at.

**Giardia trans-splicing between loci.** *Giardia*'s *Hsp90* is expressed from two ORFs 777 kb apart on chromosome 5, joined by trans-splicing; four of its nine known introns are trans-spliced. "One locus, many isoforms" does not describe this. **Correction to my first draft:** lead 71, read whole, does *not* dismiss this — it agrees it is writable:

> **why:** This pass looked about trans-spliced introns in Giardia. They exist and are counted in single digits. I recorded the cis-intron scarcity instead (PFO-272) because it is the better-anchored and more load-bearing fact, **but a sentence on Giardia trans-splicing would be supportable from PMC5224939.**

So this is deprioritised, not rejected, and the researcher's own judgement is that a sentence is available. I would go further than a sentence, because the topology (not the count) is the point. Additional located sources: `PMC8494341` (the 777-kb figure and the nuclear-organisation work), `PMC3510501` (four of nine introns trans-spliced, exons dispersed to distant genomic regions).

### 2.4 Spliced-leader trans-splicing is not a trypanosome quirk: dinoflagellates and euglenids. High cost. Zero records, zero leads, zero mentions anywhere in the book.

Because the trypanosome section is the only place the point is made, assumption 2 above cannot be stated as a fact about eukaryotes. Dinoflagellates do it independently with a 22-nt DinoSL on tandem-array transcripts; euglenids do it alongside conventional introns, "nonconventional" introns with a non-canonical code, and "intermediate" introns in one nucleus. Located, and the project holds none of it:

- `PMC11453091` (Lin — tandem arrays, DinoSL, polyprotein expression); `PMC6380556` (SL confirmed on 6,235 of 6,501 full-length *Symbiodinium* transcripts — a concrete "every mRNA" number); `PMC12014239` (6,544 retrogenes across 37 dinoflagellate species identified by a relic DinoSL — gene birth riding on a processing step); `PMC12584245`; `PMC5032977`.
- `PMC12501133` (Nomura et al., *PNAS* 2025 — the noncanonical splicing code in *Euglena* dissected with knock-ins; recent enough that a chapter written from older sources would call the mechanism unknown); `PMC11170887`, `PMC10679874`, `PMC3935182`, `PMC6221363`.
- `PMC9639853` (Waithaka et al.) carries the generalising sentence outright: SL trans-splicing occurs in at least three eukaryotic supergroups and may be ancestral rather than convergent. **A one-record fix for the whole problem**, and the project already holds a different record from a different trypanosome paper.

**Cheapest high-value expansion available:** ≈500–700 words and perhaps eight records convert the chapter's best protist section from a curiosity into a claim about eukaryotes.

### 2.5 Exitrons. High cost, and the omission is odd.

An exitron is an intron inside an annotated coding exon, with no stop codon and a length usually a multiple of three, so splicing or retaining it edits a protein rather than destroying it. It is the cleanest demonstration anywhere that "exon" and "intron" are annotation categories rather than physical ones — a claim this book makes and should pay for here. **It was found in plants first.** `grep` finds `exitron` in `research/05-long-reads.yml` and `research/07-neuro-mendelian.yml`, and in neither chapter-3 file nor the chapter text. The project knows the concept and routed it away from the chapter that owns its discovery. (The ch02 reviewer's own outline, Part C item 4, likewise lists exitrons as "one hit only … not pursued" — so it has now been skipped by two passes.)

**Correction to my first draft:** I wrote that the chapter "comes within one word of it" via a cryptic-intron sentence. That is wrong — `grep -i cryptic` on the chapter returns only "cryptic MYC2-binding site" (line 593) and "cryptic splice site use" in the trypanosome section (line 1200). The accurate and stronger statement is this: the chapter's most-cited plant source, Marquez 2012 `PMC3371709`, contains the exitron precursor finding — 1,289 introns located inside annotated coding exons, 602 of them excised in frame — and the project holds **seven** records from that paper (PFO-001, -002, -003, -312, -313, -325, -423) anchored at L7, L11, L15, L36, L42, L44, L58 and **none at the lines carrying that finding**.

Located sources: `PMC4484396` (Marquez, Höpfler, Ayatollahi, Barta, Kalyna — the defining paper, plants and human), `PMC4494720` (Staiger & Simpson — 3n length and intrinsically-disordered-region enrichment, compactly), `PMC10985678` (GC content, weak splice sites). `PMC7278070` reports exitrons in *Plasmodium falciparum*, which would let the chapter carry the concept across two of its three parts on one page.

### 2.6 HAC1 and Ire1: the chapter has the material and never draws the conclusion. Moderate cost, very cheap fix.

Lines 1024–1055 cover *Cryptococcus* HXL1 and *Candida* HAC1 at length, and say once, in a subordinate clause, that the gene is "cut by the kinase Ire1 rather than by the spliceosome". It never says the thing that matters: the *HAC1* splice sites match neither GT-AG nor AT-AC, conditional *prp2* and *prp8* mutants do not affect the reaction, tRNA ligase does the joining, it happens in the cytoplasm, and the product has a different C-terminus. If "isoform" means "product of alternative pre-mRNA splicing by the spliceosome", HAC1 is not one — which tells the reader the definition is about the outcome, not the machine. Located: `PMC4754504` (Mori's own account, stating the consensus mismatch and the *prp2*/*prp8* result on one line), `PMC549064` (Niwa, Patil, DeRisi, Walter — *HAC1* is the **sole** Ire1 substrate in yeast; the negative result makes the case clean), `PMC13703316`, `PMC6222058` (an exceptionally long *HAC1* intron in *C. parapsilosis*, so the element is not fixed). **Three records, ≈120 words.**

### 2.7 Plant alternative polyadenylation outside COOLAIR, and the fact that the plant poly(A) signal is not AAUAAA-centred. Moderate cost. Partly parked.

704 words on COOLAIR and almost nothing else on 3′-end choice. Nine records and five leads touch polyadenylation, so the topic is not unseen. Missing is the one methodological fact that makes the rest readable: the plant signal is a U-rich far-upstream element plus an A-rich near-upstream element, so every tool and intuition imported from human 3′-end biology is wrong by default in plants. Located: `PMC4493284` (HLP1 binds the FUE and NUE, named explicitly as the plant equivalents of the yeast EE and PE), `PMC3355548`, `PMC4496715` and `PMC13794405` (CPSF30 and plant-specific CPSF30-L). `PMC3814327` adds FPA autoregulating through a promoter-proximal intronic cleavage site in its own pre-mRNA, and `PMC3793224` gives FPA's *ERF4* APA a defence phenotype — a 3′-end choice with a measured consequence, which is the design standard the chapter applies to splicing and nowhere to polyadenylation.

### 2.8 The minor spliceosome's independent losses, and the decoupling result. Moderate cost. Zero records, zero leads.

The book says the spliceosome is conserved; chapters 1 and 6 cover U12 introns. Across non-animals it is conserved in outline and repeatedly gutted in detail, and which parts go missing predicts what isoforms a lineage can make. `PMC2846911` (U12 introns lost independently on multiple occasions, correlated with loss of the minor snRNAs). `PMC13685798` (Zhou et al., *MBE* 2026) carries the counterexample the book should want: heterotrich ciliates lose introns massively and **retain** the core spliceosome, against the general trend. `bio_14e52f266cc7` (Sales-Lee et al., *Curr Biol* 2021) is the most useful single item and the project holds nothing from it: *S. cerevisiae*'s 282 introns over 5,410 genes against *C. neoformans* H99's 6,941 genes and >40,000 introns, and the finding that the spliceosomal proteins intron-poor yeasts lost are the ones that suppress cryptic splice sites. The chapter already makes both arguments from other sources; this makes them mechanically linked.

### 2.9 Microsporidia and nucleomorphs: the loss story has no endpoint. Moderate cost. One record (about something else), zero chapter words.

`#sec-protists` ends with "The supergroups with nothing to report", which is the right instinct, and the floor it needs is not in it. *E. cuniculi* has <50 introns, a ~37-protein spliceosome against ~100 in yeast and ~200 in human, and splices its remaining introns *inefficiently* — the last clause is the result that matters, because a reduced spliceosome is a worse spliceosome, not merely a smaller one. `PMC3629993` (the transcriptome: most introns poorly spliced, yet AS observed), `PMC5499648` (the 37-protein figure), `PMC6009652` (a cryptophyte nucleomorph that lost introns, spliceosomal RNAs and proteins **entirely** — the actual zero), `PMC10158995` (71 spliceosomal proteins across 40 taxa: *E. cuniculi* 24/71, *Giardia* 17/71, plus a falsifiable prediction of inefficient, inaccurate, post-transcriptional splicing in *Cyanidioschyzon merolae* from composition alone). The chapter's single microsporidian record (PFO-307) is about where a fission-yeast prevalence figure comes from.

### 2.10 Introners: how an intron-poor lineage becomes intron-rich. Moderate cost. `grep introner` returns nothing anywhere in the project.

Without it, intron number across the tree reads as a one-way ratchet, which undercuts the chapter's *Dictyostelium* intron-loss paragraph. Introners are also the clearest case anywhere of a transposable element manufacturing the substrate of alternative splicing, which connects to chapter 10. `PMC3879977` (*Micromonas*, massive intron invasion), `PMC5684705` (DNA transposons generating introns at nucleosome scale), `PMC9860276` (introners in ~5% of surveyed species), `bio_d77a2c5a6d32` (introner-like elements driving the highest intron-gain rates known, in dinoflagellates — doubles with 2.4), `PMC4540971`, `PMC11282704`.

### 2.11 Polyploidy and the duplication-versus-isoform trade-off. Moderate cost, and the chapter already holds the best source and uses it for something smaller.

Plants have had repeated whole-genome duplications and animals mostly have not, so plants are the natural experiment for whether a paralogue and an isoform are substitutes. If they are, "plants splice less than animals" is a statement about history rather than about splicing — which reframes the chapter's comparative claims and its trend section. `grep` finds `polyploid` only in `research/05-long-reads.yml` and `subgenome` nowhere.

The chapter holds `hurtig2020budding` (`PMC7491326`) and cites it once, for SKI7/HBS1 being replaced by duplicated intronless genes at whole-genome doubling. That paper's general finding is stronger than the anecdote taken from it: loss of alternative splicing **repeatedly** follows gene duplication across Saccharomycotina, with WGD identified as a driver and the authors careful that neutral processes suffice. The chapter's own sentence "Gene duplication and alternative splicing reach the same destination" is the right conclusion resting on one gene. Companions: `PMC1808492`, `PMC4417111`, `PMC3333175` (vertebrate contrast), `PMC11821519` (barley pan-transcriptome: transcript variation driven by RNA processing **and gene copy number**), `PMC9034525` (a genotype-specific barley reference captures 8.69% more multi-isoform genes than a common one — the cleanest demonstration that in a crop the reference choice changes the isoform answer).

### 2.12 Unicellular holozoans: the boundary with chapter 2 is unclaimed by either chapter. Moderate cost. Zero mentions in the whole book.

"Alternative splicing complexity rose with animal multicellularity" is testable only in *Capsaspora*, *Creolimax*, choanoflagellates and relatives, and the available answer is that the regulatory toolkit predates animals while exon-skipping-rich transcriptomes arrive later, in bilaterians (`PMC6142364`, also 2.1). `grep` finds `Capsaspora` and `choanoflag` in no chapter and no research file. **The ch02 *reviewer's* Phase-1 outline** (`research/reviews/ch02/coverage/OUTLINE.md:419`, under "Part C — What I did not search") lists: "Choanoflagellates and other unicellular holozoans beyond what Grau-Bové reports. Relevant to where animal isoform biology begins, but I treated it as ch01/ch03 territory." That is a reviewer's note, not chapter 2's own position — but it means the topic has now been consciously passed over in both chapters' reviews. Located: `PMC3870316`, `PMC4877666`, `PMC4739763`, `PMC3753549`, `PMC6001378`. **The cheap fix is a sentence in each chapter saying which owns it.**

### 2.13 Plant organelles: group II introns that cannot self-splice, trans-splicing across the genome, editing that creates codons. Lower cost, because it depends on a scope decision the chapter has not made.

A plastid *rps12* mRNA is assembled from segments transcribed at different loci. A plant mitochondrial mRNA's start and stop codons may not exist in the DNA. Both are fatal to a definition of an isoform that presupposes one locus and a faithful transcript. **The chapter never states whether organelles are in scope**, which is the actual defect: silence reads as a claim. **Correction to my first draft:** no lead touches *plant* organelle transcript processing. Lead 54 is the adjacent *yeast mitochondrial* case (Rudan 2018, Koster 2023), and it shows the project has thought carefully about the spliceosomal-versus-self-splicing boundary and called it "a deliberate editorial decision rather than a research one". That decision is still open. If the answer is "in scope", the corpus is rich: `PMC10226603`, `PMC7913559` (only *rps12-1* is trans-spliced in plant chloroplasts; the discontinuous group II mechanism), `bio_5baf40836c0d`, `PMC2758277` (CRS1/CAF1/CAF2/CRS2/PPR4/RNC1 each required for distinct overlapping subsets of the 17 maize plastid group II introns), `PMC10027690` (editing efficiencies from 99.1% down to 1.0%, the low ones called collateral by the authors — so an edited transcript is a population, not a state), `PMC2731911`, `PMC8466565`, `PMC8393795`, `PMC6054151`. **Two sentences of scope are the minimum fix; the rest is optional.**

### 2.14 Plant reference transcriptomes. Lower cost for this chapter, higher for the book.

AtRTD1→2→3 and BaRTv1→2 are the best-documented case anywhere of building a reference transcript set *for quantification accuracy* and validating it against an orthogonal assay (high-resolution RT-PCR, 226 AS events from 71 genes). Human catalogues largely lack that. `AtRTD` appears in `chapters/09-catalogs.qmd` and `research/09-catalogs.yml`; `BaRT` appears **nowhere** in the project (every `grep -i bart` hit was the surname Barta or Barton). So the Arabidopsis half is covered in the right chapter and the barley half is missing from the book. Chapter 3 needs a cross-reference rather than the material. Sources: `PMC5435985` (already in ch09), `bio_56c087936c23`, `PMC4744958`, `PMC6907147`, `bio_06d30fef6c16`, `PMC9558114`.

### 2.15 Two items I wanted and did not search — so I make no absence claim about them

- **Kinetoplastid mitochondrial U-insertion/deletion editing** (gRNA-directed pan-editing, where the ORF does not exist in the DNA): arguably the most extreme case anywhere of transcript identity created post-transcriptionally. `PMC9688838` points at Benne 1986 as the origin. Routes **not** tried: `search -s abstracts "RNA editing kinetoplastid guide RNA uridine insertion"`, and a grep for "pan-editing" both plain and `--source abstracts`.
- **Wheat subgenome / homoeologue isoform assignment specifically.** Not searched.

Everything in 2.1–2.14 is a looking limit, not a corpus limit: each cited document was returned by search with a readable matched passage, and none came back abstract-only.

---

## 3. Where the chapter is unbalanced rather than incomplete

### 3.1 Two topics take a quarter of the chapter

Flowering-time splicing — FLM (757 words across two sections), MAF2 (432), COOLAIR (704) — is **1,893 words, 14.5% of the chapter, on three loci of one MADS-box clade in one species.** Resistance genes are another 1,485 words, 11.3%; those do span six plant families (tobacco, flax, tomato, rice, *Medicago*, Arabidopsis), but five of the seven gene tests are scored in transgenic tobacco or *Nicotiana benthamiana*, so the assay is narrower than the taxonomy. Together 25.8% of a chapter about everything that is not an animal.

Both sections are *good*. The FLM material refuses to resolve the dose question and says so ("The honest summary is that FLM-delta can act as an inhibitor at a dose the endogenous gene is not shown to reach"), and the resistance-gene table is the best piece of evidence-weighing in the chapter. The problem is not quality: the chapter spends its most careful writing where the plant literature happens to be deepest, and the reader finishes with a vivid picture of Arabidopsis flowering and almost no picture of the SAR supergroup.

### 3.2 "Protists and parasites" is in effect an apicomplexan section

Of ≈2,350 words on everything that is not a plant or fungus, apicomplexans take ≈850 (36%) and kinetoplastids 457 (19%). Eight further lineages share ≈1,040 at 70–200 words each, and six lineages get nothing. *Toxoplasma* is mentioned 9 times and *Plasmodium* 7; *Trypanosoma*, *Leishmania*, *Oxytricha*, *Giardia*, *Trichomonas*, *Entamoeba* and *Dictyostelium* once each.

The chapter's one-lab apicomplexan caveat is handled honestly — declared in the front matter (lines 12–14), restated at the section head (1084–1086), attached at the results it affects (1179–1180). I have nothing to add to it. But that caveat describes the *independence* problem, not the *proportion* problem: the lineage with the heaviest single-lab dependency is also the one given the most room, and the chapter does not say so.

### 3.3 One general claim resting on one organism, stated as a kingdom fact

The strongest instance is `#sec-class-balance`:

> Arabidopsis follows the second pattern, with intron retention the single commonest event class in that survey, at roughly two fifths of everything the transcript assembly detected

The plant-versus-animal contrast is built on that one 2012 *Arabidopsis* survey of flower and seedling tissue, plus a fungal survey's introduction citing earlier work. The chapter does add both right qualifications — the retention-ratio point (≈73% below 1) and the tissue-and-growth-condition dependence from maize — which is more care than most treatments give it. What it lacks is a second species measured the same way. `PMC4374538` (Chamala et al.) has conserved AS events across nine angiosperms with 70.4% in *Amborella* and 64.4% in grape; `bio_40542e4d7079` (Martín, Márquez, Mantica, Duque, Irimia, *Genome Biology* 2021) compares *Arabidopsis* AS landscapes against animal models directly and reports the division of labour reversed — plants using AS disproportionately for stress response rather than for tissue identity. Neither is in any research file. The second is the best plant-versus-animal source in the corpus and it would change what the chapter's plant sections are *for*. (Snippet strength only; the lines need reading whole before this becomes a claim.)

### 3.4 Within the fungi, the balance is right and the subject drifts

Fungal coverage spans the forty-fold intron range properly (*Candida glabrata* 2.4% to *Cryptococcus* >99%), has fission yeast as the intermediate, and carries the Grützmann complexity ladder. Well done. What drifts is subject: the 336-word "A yeast that keeps introns it almost never uses" section plus the 127-word GLC7/RPS22B/YRA1 trio — **463 words, not the 630 I first wrote** — are about what an intron *does*, not about what an isoform does. The chapter half-admits it: "That makes an intron a lever on the splicing machinery's workload rather than a coding element."

---

## 4. What I would cut, quoted

Standard: length dictated by content, important aspects kept, minutia dropped. **Total recoverable ≈800 words** (I over-claimed 1,050 before re-measuring each span), which is close to what 2.4, 2.5 and 2.6 together need.

### 4.1 The MAF2 transgene-integrity forensics (lines 251–269, span 178 words; ≈110 cuttable)

> Those authors repeated the test in an accession null for FLC and MAF2 expression, which also fails to express MAF3 and MAF4 properly, so that co-suppression of relatives could not confound the result.

> On the second point, those authors checked expression with a primer pair at each end of the insert, and only a subset of lines expressed both ends [@rosloski2012maf2variants]. That association between proper expression and phenotype is the ground on which they attribute their own short-day late flowering to the transgenes [@rosloski2012maf2variants].

The section already reaches the right verdict — "The disagreement stands unresolved in the literature" — and the reader does not need the construct audit to accept it. **Keep** the photoperiod sentence, which rules out the obvious reconciliation. Reduce the rest to: the two studies differ in genetic background and transgene integrity, and neither difference resolves them.

### 4.2 The 2014 review arguing with itself about flax *L6* (lines 496–514, span 198 words; ≈160 cuttable)

> A 2014 review raises the objection that the flax M locus is itself alternatively spliced and could substitute in trans for splicing at L6. It reasons from a potato case where a related protein complemented a truncated one [@yang2014plantimmunity]. The same review then rebuts its own objection, on the ground that transient co-expression of the intronless transgene with its matching effector still gave an apparent hypersensitive response [@yang2014plantimmunity].

Five consecutive sentences source a secondary to raise an objection, withdraw it, and substitute a different one — in a chapter whose own rule is that a review is not a primary. **Keep** the one durable sentence: the negative cases rest on transient expression, which has not been established as a way to test what splicing does for a resistance gene. Cut the self-rebuttal, the potato analogy and the stunted-line anecdote.

### 4.3 The three yeast intron-function paragraphs (lines 806–818, 127 words — cut all), and trim the 336-word 2019 pair by about half

> An intron in the untranslated leader of the small ribosomal subunit gene RPS22B splits a clonal population in two under osmotic stress, making protein levels bimodal [@lukacisin2022intronheterogeneity]. The two subpopulations then trade against each other. Low-protein cells outlast sustained starvation, while high-protein cells recover faster from a brief one [@lukacisin2022intronheterogeneity].

> Deleting a predicted RNA structure from inside the GLC7 intron, while leaving the intron in place, removed the cell's ability to respond to salt stress. The structure acted only when present on the same molecule [@hooks2016intronicrna].

GLC7, RPS22B and YRA1 are three good results about what an intron does to gene expression. None is an isoform — in all three cases there is one product. The preceding 2019 intron-deletion pair already makes the "introns do work other than coding" point the section needs, and can come down to roughly half its 336 words.

### 4.4 The HEH1 membrane-topology assay (≈lines 839–847; ≈60 words of the detail)

> An inducible protease tested which tagged terminus could be reached from the nucleoplasm. The long product crosses the membrane twice with both ends facing the nucleoplasm, while the short product crosses once and leaves a short tail in the perinuclear space [@grund2008src1].

**Keep** that the two isoforms sit in the inner nuclear membrane in different orientations — that is the isoform fact. Cut the protease method and the topology detail. **Correction to my first draft:** HEH1 is ≈237 words, not 787. The 787 figure was the whole "Two loci where the choice has a consequence" block, which is inflated because the Meiosis `###` heading sits inline at line 854, so that block swallowed 437 words of meiosis material. HEH1 is the chapter's best fungal isoform case and is already about the right length; the four things worth keeping are the orientation difference, the four-nucleotide 5′ splice site choice, the late decision taken inside the spliceosome, and the ESCRT-III result.

### 4.5 The two weakest crop alleles (OsLG3b lines 636–643, 90 words; TaGS3 lines 645–650, 80 words)

> In tropical japonica rice, six SNPs at the OsLG3b locus change how the OsMADS1 transcript is spliced, and that splice variation was associated with grain length in a candidate-region analysis [@yu2018oslg3b].

The chapter's own hedge is the reason to cut it: an association in a candidate-region analysis carried by six SNPs, inside a 755-word section that opens by saying the effect sizes "are not large". The Waxy case (one base at a splice donor, CRISPR intron deletion moving amylose 13% → 24%, and the control allele where it does nothing) and TaGW2 (one broken splice site making two different products) carry the section. TaGS3 and OsLG3b are padding.

### 4.6 A trim, not a cut: the prokaryote-sampling clause (lines 64–67, 33 words)

> More than half the headline species count is prokaryotic and was sampled rather than surveyed, since annotations were available for 694 eukaryotes and 400 archaeal and 400 bacterial genomes were added at random

A correct and useful caveat spending three clauses on prokaryote sampling in a chapter about non-animal eukaryotes. The load-bearing number is 694 eukaryotes; drop the 400-and-400.

### 4.7 What I would not cut, against expectation

The opening 753 words and the 693-word trend section look like methodology and read like a digression on a first pass. They are the chapter's argument. The Kim/Ast mouse-and-rat pair, the Grützmann 0.82→0.16 correction, the Chen 112→47 attrition with the six-protists-ten-plants survivor count, and the *Cryptococcus* 4.2%-against-18.2% fourfold gap inside one paper are four independent demonstrations of the same point, and the closing position — "Any single number offered for an organism is a property of the assay as much as of the organism" — is earned. If the chapter has to lose 2,000 words, none should come from here.

---

## 5. The chapter-9 records that belong here

I read all 37 records in `CAT-540`–`CAT-576` whole, notes included, and traced how the routing is actually recorded. **Two corrections to the brief.**

**First, the recorded routing is 3 + 6, not 2 + 4, and I could not locate the source of "2 + 4".** I grepped `RESUME.md`, `research/ALLOCATION.md`, `research/AGENT-BRIEFS.md` and all of `research/reviews/` for those CAT ids. The routing appears in exactly two places, both as free text rather than as fields on the records. `research/09-catalogs.yml`:

> CAT-549, CAT-553 and CAT-554 belong in the animal and plant chapters at least as much as in chapter 9, and CAT-549 most of all … Chapters 2 and 3 hold no record from any of the four documents read here, and neither chapter's research file mentions BRAKER, TOGA, Liftoff, AUGUSTUS or the Earth BioGenome Project.

and `research/reviews/ch09/gaps/TREE-REPORT.md:140`:

> `CAT-549`, `CAT-553` and `CAT-554` belong in chapters 2 and 3 at least as much as in 9 … `CAT-540` to `CAT-543`, `CAT-551` and `CAT-552` serve all three chapters.

So: three that belong plus six that serve all three chapters. Nothing anywhere says two and four. The nearest candidate for where "2 + 4" came from is that exactly two leads in `09-catalogs.yml` have a `why` beginning "Chapter 3" — but one of those is about a *Physcomitrella* finding, not about these records, so I cannot confirm it.

**Second, no record in the range carries a routing field.** The routing lives only in those two prose locations, so a writing pass working from records alone would never see it. That is this project's known "digest hides record notes" defect, showing up on routing rather than on caveats.

**Third, my nine are not the project's nine.** I add `CAT-550` and `CAT-572` and demote `CAT-543` and `CAT-552`, for the reasons given below.

**Belong in chapter 3 outright (9):**

| Record | Why |
|---|---|
| `CAT-549` | Annotation transfer recovers only the splicing already present in the source genome, and the benchmark's own authors call the method less useful to anyone asking how splicing itself evolves. This is the mechanical bound on every non-animal isoform count the chapter reports, and this chapter is the book's place for "how splicing evolves". The sharpest of the set, as the brief says. Its note is explicit that this is reasoning from how the method works and reports **no** failure rate, so no chapter sentence may put a number on it. |
| `CAT-572` | The same method tops the benchmark's proteome-completeness ranking in every vertebrate but dog, **and does less well in monocots**. It must travel with `CAT-549` or the caveat has no anchored ranking to attach to, and the monocot clause is a plant fact this chapter owns. Note's rule: per clade and per metric, so no sentence may call it best overall. *(My addition.)* |
| `CAT-550` | The benchmark covers six groups and 21 species, all animals or flowering plants. This bounds every tool-performance statement the chapter could inherit, and its note's forbidden reading — the complement of the list — is exactly the error a chapter about fungi and protists would make. *(My addition.)* |
| `CAT-540` | 169 of 1,913 flowering-plant reference genomes carry an NCBI annotation, against 1,101 of 9,651 metazoan. The plant figure is a chapter-3 number and is not in this chapter. |
| `CAT-541` | Under half of the eukaryotic reference genomes NCBI hosts are annotated, and under a fifth of all eukaryotic genomes it holds. Both are inequalities in the source; the note forbids converting either to a point estimate or subtracting them. |
| `CAT-542` | The entry conditions — chromosome-level assembly plus pre-existing RNA-seq for that species — are the best explanation in the corpus for why the chapter's protist lineages have no isoform catalogue at all. **The record I would copy first after `CAT-549`.** |
| `CAT-551` | ≈10,000 eukaryotic genomes sequenced against ≈2 million known species, 0.5%, with the Earth BioGenome Project and Darwin Tree of Life launched against that. It is the denominator for the phrase "the rest of the eukaryotes" in the chapter's own title. Note forbids carrying the paper's 1.8-million forecast. |
| `CAT-553` | The transcript classes still needing a human curator are short, intronless, antisense, chimeric, pseudogenes, and anything poorly conserved between species. Every one is a chapter-3 category: COOLAIR is antisense, ciliate introns are 15–45 nt, *Giardia*'s trans-spliced genes look chimeric, and "poorly conserved between species" is every protist here. Note: an argument about what is challenging, not a measured error rate. |
| `CAT-554` | The four-tier sampling proposal — one species per class, order, family, genus, at falling assay depth — is the only concrete answer in the corpus to "what would it take to cover the tree". Note: the line's own verb is that one *could* devise such a hierarchy, so reporting it as a programme would turn a proposal into a finding. |

**Worth copying, lower priority (4):**

- `CAT-546` + its premise `CAT-544`. **Correction: this pair is *not* in the project's routing** — neither the `09-catalogs.yml` lead nor `TREE-REPORT.md` mentions it, and I think that is an oversight. `CAT-544` says seven of twelve benchmark configurations return protein-coding genes only; `CAT-546` records the authors' *presumption* that non-coding RNA and untranslated regions therefore go missing, and its note names exactly why it matters here: "an isoform catalogue without untranslated regions cannot carry alternative first or last exons." That is this chapter's trypanosome section in one sentence — alternative SL-addition and poly(A) sites *are* alternative first and last exons, and a coding-only annotation cannot hold them. `CAT-546`'s note also flags that a reviewer's summary turned the presumption into a finding, so any claim must say "presumption".
- `CAT-543` (the centralised pipelines cannot keep pace). True and relevant, but a forecast with no rate on the line; one attributed clause at most. *(Demoted from the project's list.)*
- `CAT-552` (annotating the rest on a small share of the human genome's resources). Unquantified expectation in a perspective piece; one attributed clause at most, and its note already routes the interesting half to a lead. *(Demoted from the project's list.)*

**Do not copy (24):** `CAT-545`, `CAT-547`, `CAT-548`, `CAT-555`–`CAT-571`, `CAT-573`–`CAT-576` — the human-catalogue material: why GENCODE and RefSeq both exist, the HGNC's nomenclature role, the 2,603 disputed coding genes and their categories, the restricted-comparison convergence, and the APPRIS/GENCODE relations of the recounting group. All chapter 9. Two borderline, both cross-reference rather than copy:
- `CAT-548` — where the benchmark needed an external standard it used another automatic annotation, called "putative" by its own authors. That generalises to this chapter's whole subject: outside a handful of organisms there is no truth set.
- `CAT-559` — ≈13 years of wall-clock manual annotation for one pass over the human genome, the cost benchmark against which a curated protist annotation is never going to happen. Tempting, and its note is emphatic that the figure cannot be divided into or multiplied out of a person-year rate, which is exactly what a chapter-3 sentence would want to do with it. Leave it in ch9.

**Two further items the brief did not mention.**

1. `research/09-catalogs.yml` holds an anchored, unrecorded finding routed explicitly here:

> A non-human annotation project whose inclusion decision is documented and which was read but not recorded: the Physcomitrella patens V1.6 reannotation incorporated alternative splicing into a released genome annotation for the first time, producing 3,500 loci with alternative splicing, 10.8 per cent of the total, at an average of 2.52 transcripts per locus … (PMC3729371 L90).
> **why:** Chapter 3 owns plants as biology, but this is the decision to put alternative splicing into a reference at all, taken in a non-model organism

Promote this to a chapter-3 record. It is the first time anyone put alternative splicing into a released reference annotation, it happened in a moss, and the chapter currently contains no non-angiosperm plant at all (`Physcomitr`, `moss`, `bryophyte`, `fern`, `gymnosperm` all return zero matches in the chapter text).

2. A chapter-9 lead records a within-document grep, with the case spelled out on seven spellings, finding **no fungus among the benchmark's 21 species**, and no result at all for how those twelve configurations behave on a fungal, protist or non-vascular-plant genome. That is the specific caveat that stops this chapter inheriting a tool ranking measured on clades it does not cover, and it is expensive to re-establish.

---

## 6. What this chapter most needs — my honest view

**The count was the wrong worry.** Fungal dominance is not the problem; plant dominance is, and it is a smaller problem than it looks, because the plant material is the best-written part of the chapter and the fungal material properly spans the forty-fold intron range. The real deficit is structural, in two halves.

**First, the chapter has no argument about what an isoform is.** It is a taxon tour with an excellent methodological frame bolted on at each end. The frame — that every prevalence number is a property of its assay — is genuinely first-rate and more careful than the literature it draws on. But it is an argument about *measurement*, and the reason the author says the tree of life is the centre of this book is presumably that outside the animals is the only place the book's *definition* can be tested. Four assumptions are available; the chapter tests one. Reorganising around which assumption each lineage breaks costs no new research for two of the four: the trypanosome section already breaks "an isoform's 5′ end is its own promoter's output", and the HXL1/HAC1 material already contains the fact that an Ire1-cut mRNA is not a spliceosomal product. Both need a sentence drawing the conclusion, not a new source.

**Second, the three cheapest fixes are in the same place.** Roughly 1,000 words and perhaps 15 records would (a) generalise SL trans-splicing to dinoflagellates and euglenids, turning the chapter's strongest protist section from a quirk into a claim about eukaryotes; (b) add ciliate alternative DNA processing and *Giardia*'s 777-kb trans-spliced gene, the hardest counterexamples to the book's working definition, currently absent; and (c) add exitrons, discovered in plants, held in two other chapters' research files, and missing from the one chapter that owns their discovery. Section 4 identifies ≈800 words of minutia that would pay for most of it.

**Third, and I would act on this first because it is one document:** `PMC2397502` sits in lead 78 with its line numbers located, its R² of 0.73 read, and the researcher's own note that it "would give the chapter a mechanistic reason for the intron-retention-versus-exon-skipping contrast rather than a bare observation. I read only those three lines and wrote no claim from them." That assessment is right, the paper is held, and the chapter's headline fact has been resting on a secondary's introduction ever since. Add `PMC6142364` beside it and the chapter acquires the spine it lacks for the price of two documents.

**What I would not touch:** the opening and the trend section, the resistance-gene table and its refusal to resolve into a rule, the FLM dose argument, the apicomplexan single-lab declarations, and the closing sentence. A deepening pass that pads the protist sections by thinning the methodological frame would make the chapter worse.

**One procedural note.** Three of the gaps above (McGuire, *Giardia* trans-splicing, the organelle scope decision) are recorded in the 82 leads together with the reasoning that produced them, and the chapter-9 routing lives in two prose locations rather than on any record. A writing pass reading records alone sees none of it — the known digest-hides-notes defect, this time on routing rather than on caveats.

---

### Errors I corrected in this report before delivering it

Flagged by a reviewer that saw my working, and verified against the files:
1. I claimed the chapter "comes within one word" of exitrons via a cryptic-intron sentence. False — `grep -i cryptic` on the chapter finds only "cryptic MYC2-binding site" and "cryptic splice site use". Replaced with the verified and stronger statement about the seven PFO records from `PMC3371709` and the lines they do not anchor.
2. I wrote that `CAT-544`/`CAT-546` were "in the project's routing". They are not; flipped.
3. I called the brief's "2 + 4" wrong. I now say only that the recorded routing is 3 + 6 in two places and that I could not locate the source of 2 + 4.
4. I rebutted the *Giardia* lead from a `grep -A6`-truncated sentence. Read whole, the lead says a sentence *would be supportable*. Corrected.
5. I said I had "confirmed full-text holdings for every doc_id". Downgraded to the evidence standard stated at the top.
6. I attributed the holozoan hand-off to chapter 2; it is the ch02 *reviewer's* outline. Corrected.
7. "630 words" of off-subject fungal material double-counted nested spans; it is 463. HEH1 is 237 words, not 787. Cut total is ≈800, not ≈1,050. Per-lineage protist estimates re-measured span by span.
8. "One plant family" was wrong for the resistance genes (six families); the narrowness there is the assay host, not the taxonomy.
9. Lead 54 is about yeast mitochondrial introns, not plant organelles. Corrected in 2.13.
10. Section 2.15 retitled: those two items were not searched, so I make no absence claim.