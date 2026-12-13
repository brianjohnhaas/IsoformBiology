# Corrections applied to ANM-036 to ANM-105 from REVIEW-2026-12-12

Corrections pass, 2026-12-12. Block at
`research/reviews/ch02/records/BLOCK-02-corrections-2026-12-12.yml`.
Nothing in `research/02-animals.yml`, the chapter or `research/drafts/` was
edited; no `git add` and no commit. No `.merged` marker sits beside the block:
the merges this pass ran were on copies in its own scratch directory.

**Every amendment below was written from the cited line read whole in this
pass.** Each document was dumped once with `paperclip cat --full` into this
pass's own scratch directory and read locally with a helper that prints a line in
full and logs which line it printed. The review's proposed replacement sentences
were treated as pointers to lines, not as text, which is what that review itself
asks for, since it declares that it supplied them against the standing brief.

**Truncation disclosure.** An earlier draft of this hand-back claimed no corpus
read in this pass passed through a character cap. That was false and is corrected
here rather than quietly dropped. These display calls piped a corpus read through
`cut -c`: the head of `PMC6142364`'s dump; `PMC6142364` L37, L38 and L159, and
the reference-list grep that printed L159, L160 and L184; `PMC7291018` L47, L48
and L64; `PMC8382921` L47; `PMC7085901` L53; and four `meta.json` greps at
`cut -c1-200`. I did not keep a running count, so treat that as the set I can
name and not a guaranteed complete one.

**Every line any finding here rests on was then re-read whole from its dump**,
with the output printed and not suppressed: `PMC6142364` L37, L38, L159, L160 and
L184; `PMC7085901` L53; and the `meta.json` fields of `PMC2397502` and
`51140398`, read to the closing quote. Three earlier runs that re-read
`PMC7291018` and `PMC8382921` lines sent output to `/dev/null` and so do not
count as re-reads; those lines had each been printed in full earlier in the
session by an uncapped call, which is what the read log records.

**The re-reads changed two things.** `PMC2397502`'s `meta.json` field is
`pmc_id`, not `pmcid`, and `ANM-117`'s note named it wrongly until the uncapped
read. And `PMC7085901` L53 is now genuinely opened, where an earlier draft of
this file cited it as verified without my having printed it. No finding here
rests on a capped read.

## Tally

| | count |
|---|---|
| records amended | **21** |
| of those, `claim:` rewritten | **12** |
| new records written | **3** (`ANM-115`, `ANM-116`, `ANM-117`) |
| entries in the block | **24** |

Amended: `ANM-036`, `ANM-037`, `ANM-040`, `ANM-050`, `ANM-051`, `ANM-052`,
`ANM-053`, `ANM-054`, `ANM-059`, `ANM-062`, `ANM-066`, `ANM-071`, `ANM-072`,
`ANM-074`, `ANM-075`, `ANM-084`, `ANM-085`, `ANM-093`, `ANM-095`, `ANM-097`,
`ANM-099`. New: `ANM-115`, `ANM-116`, `ANM-117`.

All five of the records the review ranks as "should be fixed before the drafts
merge" are done: `ANM-052`/`ANM-053`, `ANM-075`, `ANM-074`, `ANM-066`,
`ANM-071`.

Nineteen entries are **patches** carrying only `id`, `claim` and/or `note`, so
`merge_blocks.py` leaves `source`, `evidence` and the stored quote untouched.
Five are **whole records** — `ANM-053`, `ANM-054`, `ANM-071`, `ANM-084`,
`ANM-085` — sent that way only because their `lines:` and `anchor:` change,
which `merge_blocks.py` reads as a replacement; every other field in those five
is the base file's own text, `ANM-053`'s and `ANM-084`'s claims included, and
**no stored quote was altered anywhere in this block.** Three are new records.
Twelve claims changed, counted by diffing each block claim against the base file
rather than by counting entries that carry a `claim:` key, which would have
given fourteen because two whole records carry their claims verbatim.

## The verbatim span: `ANM-062`

Resolved by restating, not by keeping the quotation.

`PMC8797185` L46, read whole, ends: `...qualifying it as a master regulator of
neural-specific splicing in Drosophila`. The eight-word run from `a master` to
`Drosophila` stood inside `ANM-062`'s `claim:` field as a marked, attributed
quotation. The claim now ends `...and a further 36 were sensitive to it, and
those authors reach the same ranking for it on that line.` L46's own phrase is
indefinite — *a* master regulator — so the replacement claims no superlative and
makes the ranking the authors', with the book's own characterisation already
standing in the claim's first clause. The figures and the attribution survive; the source
phrase is gone from the record, so there is nothing for a writer to lift and
unquote.

The note records the removal as a kind 1 fact about the record's own history,
says why `check_claim_echo.py` cannot see such a span (this record's stored
quote is the different `up to one-third` span of the same line), and forbids
reintroducing the source phrase. The note also now carries the point the review
raised as remark R4: L23 gives the same up-to-one-third figure over *all neural
exons* where L46 gives it over *neural-enriched exons with sufficient read
coverage*, and the claim uses the narrower one, so the L23 anchor must not be
used to widen the denominator back out. Verified at `PMC8797185` L23 and L46.

## The 12 claim-level amendments

Each entry: what changed, where it was verified.

### `ANM-040` — `across animals` to `in most animals`
`PMC6142364` L89 opens `Remarkably, most animals showed high fractions of 3n
exons among their ES events`, and the low-skipping and
secondarily-simplified animals `often have strong 3n biases`. One word out, two
in; nothing else in the claim moved. Verified at L89.

### `ANM-051` — `conclude` down to what L5 actually does
L5 says `Here we propose an alternative, nonadaptive explanation` and closes
`Our evidence for this explanation suggests that...is generally nonadaptive, as
in species with much lower editing activities`. The claim now reads `...the
authors read their own evidence as suggesting that protein-changing editing in
coleoids is generally not adaptive, as in species whose editing activity is far
lower` — the line hedges twice and the claim no longer out-runs it. `animals`
became `species`, which is the line's wider scope. The note's sentence claiming
the claim already said `propose` is replaced by one saying the claim attributes
rather than concludes. Verified at `PMC6881472` L5, L44, L45.

Also in that note: the method is no longer called `maximum likelihood` as
though the line said so. L45 names `the codeml program in PAML4` and `the best
joint inferences of all interior nodes`; the note now says that, and marks
"maximum likelihood" as this project's description.

### `ANM-054` — the fly and bee comparison attributed, `lines:` widened to `L8,L10,L25`
L10, the only line cited before, carries the over-representation and the rarity
of cross-order conserved recoding and nothing else in the claim. The
flies-and-bees comparison is at L25, in the introduction, as background to the
question — `Given the overall prevalent nonsynonymous editing in Drosophila
(Diptera) and honeybees (Hymenoptera), it remains unclear whether...` — and
nothing is measured there. The first-editome status is at L8 (`Hemiptera, the
fifth largest insect order where RNA editing has not been studied yet`). The
claim now reads `...protein-changing edits were over-represented, which those
authors frame against the prevalence that earlier work had reported in flies and
bees, while...`, so a chapter sentence can no longer present the comparison as
this study's result. Verified at `PMC10937787` L8, L10, L12, L25.

**I did not add L12**, which the review also names for the first-editome
status, because `ANM-055` cites `PMC10937787` L12 and adding it would have
created a shared anchor needing reciprocal declarations on both records for no
gain; L8 carries the fact. The note says so and names L12 and `ANM-055`.

### `ANM-059` — the authors' own lean restored to the claim
L49: `We think that this second scenario is less likely, as the convergent
evolution of the stem–loop 3 motif would need to be accompanied by parallel
coevolution of the interaction with the polyadenylation machinery`. The record
was understating its source. The claim now carries the lean and its reason,
attributed; the note no longer says the claim keeps a preference it did not
contain. Verified at `PMC7668243` L49.

### `ANM-062` — see "The verbatim span" above.

### `ANM-071` — all four groups L68 names, and the exclusion list attributed
`PMC6142364` L68, read whole, names **four** groups in which retained introns
were the shorter ones: `chordates (vertebrates and the tunicate Ciona
intestinalis), S. arctica, Vitis vinifera, and unicellular algae (Micromonas
pusilla, Cyanophora paradoxa, Emiliania huxleyi, B. natans, or Guillardia
theta)`. The claim kept two. It now names all four and reads: `...while the list
those authors give of where it did not hold runs to most other animals and to
unicellular holozoans, fungi and the other protists that also retain introns
often`.

**Where I disagree with the review, in both directions.** It proposed repairing
the exclusion list by inserting `other` — "nor in the other unicellular
holozoans" — and said itself that the insertion is this project's reading rather
than a correction against the line. I did not insert it: L68's list reads `but
not in most other animals, unicellular holozoans, fungi, or other protists`, and
putting a word into it would speak this project's repair in the authors' voice.
The claim reproduces the list unresolved instead.

In the other direction, the review treats "*S. arctica* is a unicellular
holozoan" as its own inferential step, kind 3. **It is not.** `PMC6142364` L32
states it: `the ichthyosporean Sphaeroforma arctica had the highest FES,sp among
unicellular holozoans`. So the clade label is kind 1, it is in the claim, and
`lines:` is widened to `L32,L68`.

What is genuinely kind 3 is something neither the review nor an earlier draft of
this block separated out: **whether L68's `most` governs only the animals or the
whole list.** On the first reading the exclusion takes in the clade L32 puts
*S. arctica* in, which is one of the groups where the relation does hold; on the
second nothing overlaps at all. The line does not settle it, so the note records
both readings as this project's parse and the claim asserts neither. An earlier
draft of this block put the overlap into the claim as a clause, which would have
been a judgement resting on one parse; that clause is gone. The kind 2 rule that
holds under either reading stays in the note: no chapter sentence may say the
pattern failed in the unicellular holozoans as a whole.

The note quotes L68's ten-word exclusion list, marked and attributed, because the
parse turns on the exact wording. That is the one deliberate source quotation in
this block and it sits in a note, never in a claim.

The widening to `L32,L68` creates a shared anchor with `ANM-036`, declared on
both records, with the quoted spans on L32 and L68 and so non-overlapping. Two
further things the review did not flag: the old note attributed `the
ichthyosporean Sphaeroforma arctica` to L68 read whole, where L68 gives the name
with no clade on it, and it called *V. vinifera* "the grapevine", a gloss that
appears nowhere in the document — a case-insensitive search for `grape` returns
zero — so the claim now gives the binomial alone. Verified at `PMC6142364` L27,
L32, L68.

### `ANM-072` — the association was measured, not the explanation
L72 measures `a widespread correlation between high IR rates (rIR,in) and lower
expression levels in 28 out 37 species where the relationship was significant`
and offers two non-exclusive readings without choosing. The detection argument
— that retained introns went undetected in EST-based work — is at L28, a
different line, and is an inference from the association rather than a test of
it. The claim now opens `The association on which the explanation for the
retention-heavy picture rests was itself measured:` and the figures are
untouched. A kind 1 note sentence records what L72 does and does not test.
Verified at `PMC6142364` L28, L72.

### `ANM-085` — both denominators refused, `lines:` widened to `L57,L59`
L59 gives `approximately 80% of the resulting larvae were developmentally halted
at the prepupae stage` and `Around 20% of the Ldethrb hypomorphs shed their
larval exuvia and became pupae, with blackened wings`, and attaches neither
figure to a stated base. L57 separately reports `around 20% larval mortalities
were noted before entering the soil` for either isoform-specific dsRNA, with
`the remaining approximately 80%` burrowing normally. So the claim's `remaining
fifth` collided with a different fifth that had already died. The claim now
carries both figures and says what L59 actually does with them: it gives them as
shares *of the resulting larvae* and *of the hypomorphs*, and what it does not say
is whether either base takes in the fifth that died before burrowing. An earlier
draft of this block said L59 "attaches neither to a stated base", which L59
contradicts — it names both bases — so that is corrected here. The phenotype
conclusion is also moved into its own sentence, because the edit had left it
hanging off the mortality clause, which it does not follow from. L57 is now cited; it creates no shared anchor, since
`ANM-084` cites L55 and L58.

The same note's second defect is also fixed. It put the shared-region reagent at
`more than 80 per cent of larvae...at L51 and L52`. L51 is the Figure 4 legend
and says `more than 80% of the Ldethr RNAi larvae remain as prepupae`; the body
at L52 says `More than 80% of these Ldethr RNAi prepupae mined into soil`
failed to pupate, after giving 78 per cent as the share with moderate or slight
defects. The note now states both denominators, says SCHEMA bars the legend as a
sole anchor, and forbids any chapter figure for that reagent. Verified at
`PMC7736071` L51, L52, L55, L57, L58, L59.

### `ANM-093` — `messages` to `isoforms`
L18: `we estimated that approximately 60% of sDscam mRNA isoforms arose from
trans-splicing`. One word, and it was the one the record's own kind 2 rule
forbade. The note now says why the claim says isoforms, pointing at the same
line's stage- and stress-dependent use of the constant and variable regions.
Verified at `PMC9258826` L18.

### `ANM-095` — a majority and an all, kept apart
L20: `The majority of ATG1 morphants showed a curved-tail phenotype...whereas
all ATG2 morphants displayed smaller eyes...and a yolk tube agenesis`. The claim
had levelled the two; it now reads `the tail curved in most of one group, while
every embryo in the other had smaller eyes and no yolk tube`. Verified at
`PMC6141775` L8, L20, L26.

### `ANM-097` — the protein clause dropped, and why it cannot be anchored
The claim ended `...which changes which isoform is present rather than how much
protein there is`. L47 names the morpholino's target junction and L48 reports
the RT-PCR bands; neither measures protein. **Here I go further than the
review**, which left open that a later pass might anchor the clause at the
document's blot work. I read L64 whole: it is a western blot of *TDP-43*
knockdown efficiency in a TDP-43 morpholino experiment, not a measurement of how
much neurofilament light protein these embryos hold. I then searched the dumped document
case-insensitively for `blot`, `western` and `antibody`, which returns L38, L40,
L64 and L74, and printed all four: L38 is the Western blot methods heading, L40
is the procedure and names **two antibodies only, against tubulin and against
TDP-43**, L64 is the blot result, and at L74 those authors say the multiple bands
reported for the mammalian protein come from other work and remain poorly
characterised. A second search, for `protein`, `immuno` and `stain`, returns 26
lines; I printed the five that put this gene beside protein or antibody, and the
protein work among them is on **eGFP-tagged** neflb — its distribution in motor
neurons at L58, its assembly competence in a filament-free human cell line at L60
— which is localisation and assembly, not how much endogenous protein a morphant
embryo holds. So nothing these searches reached measures protein quantity, and the
clause is dropped. **The note scopes that as not found by those reads and those
searches, not as an absence over the paper**, which is how `ANM-074`'s absence is
scoped two records away. Verified at `PMC7291018` L38, L40, L47, L48, L58, L60,
L64, L74.

### `ANM-099` — an unchanged wild-type band, not an absence
L26 says the roughly 43 kDa form `is specifically upregulated in the
tardbpfh301/fh301 mutant embryos and is encoded by the tardbpl-FL transcript`,
and separately that `no change in the 43 kDa band (representing the Tardbp
protein) was observed in tardbpl AMO injected WT embryos`. The claim's `absent
from wild-type siblings` is not there and is the hazardous reading, because a
blot cannot separate an absence from a different protein of the same apparent
mass. The claim now says the wild-type band of equal mass is the ordinary Tardbp
protein and does not move when those embryos are given the same antisense
reagent — worded that way rather than "when the novel isoform is knocked down",
because `ANM-100` records that the reagent is not isoform-restricted and lowers
both products of the locus. Verified at `PMC3658164` L26,
L28.

## The cephalopod independence finding — `ANM-115`, plus `ANM-052`, `ANM-053`, `ANM-050`

Written as a byline record of its own, in the shape of `PRO-418` and `PRO-419`
in `research/11-transcript-to-protein.yml` (read first): claim states printed
names and printed positions, the audit quote is the reference entry, the
name-string-to-person step is declared SCHEMA kind 3, and the note carries WHAT
THIS LICENSES and a Use-with list.

`ANM-115`, on `PMC8382921`, `lines: L3,L57,L140`. Every name was counted off the
dumped line one at a time in this pass:

- **L3**, the byline, four name strings: Yoav Shoshan, Noa Liscovitch-Brauer,
  Joshua J C Rosenthal, Eli Eisenberg.
- **L140**, its own reference 34, ten name strings: Liscovitch-Brauer N, Alon S,
  Porath HT, Elstein B, Unger R, Ziv T, Admon A, Levanon EY, Rosenthal JJC,
  Eisenberg E. Three of the four byline strings are in those ten —
  Liscovitch-Brauer first, Rosenthal ninth, Eisenberg tenth. Shoshan is not.
- **L57**, the data section, lists previously described sequencing data for six
  species and places `(Liscovitch-Brauer et al. 2017)` at the end of a
  semicolon-separated list, after the *Nautilus pompilius* entry; *Octopus
  vulgaris* and *Sepia officinalis* have no citation attached. The note says how
  many species that covers is a reading of punctuation, and the claim says only
  that the study is cited there for data reused in this paper.

**Where I improve on the review's chain.** It identified L140's entry as
`ANM-050`'s source by routing through `PMC6881472` L39 and L94. L140 ends with
a PMID, **28388405**, and that is the `pmid` in `51140398`'s own `meta.json`
(read to the closing quote). The **title** and the **year** also match
`ANM-050`'s source block; the journal, volume and pages do **not**, and an earlier
draft of this hand-back and of `ANM-115`'s note wrongly said they did —
`ANM-050`'s `journal` field is the literal `RESOLVE_FROM_DOI` and the block
carries no volume and no pages at all. The note now says so, and says that those
two of L140's fields have nothing in this file to be checked against until
`resolve_metadata.py` is run. The identification itself still stands on the PMID
and the title, inside the corpus, so `ANM-115` does not need the third document.

Reciprocal declarations added on `ANM-052` and `ANM-053`, naming `ANM-115`,
L3, L57 and L140, and marking the kind-3 step. `ANM-050`'s note now carries the
cross-reference too, including that its own ten-name byline is readable at
`PMC8382921` L140 although its own document holds none. No other record in
`research/02-animals.yml` cites `PMC8382921` L3, L57 or L140, checked record by
record.

`ANM-053`'s third clause is also fixed. The claim says the later paper rejects
the conclusion rather than the finding; that is on **L6** (`Here, we show that
this hypothesis fails to explain the evolutionary dynamics of recoding sites in
coleoids`), and L28, which the record cited, in fact ends by allowing that the
nonadaptive mechanism could account for its own results. L6 is now in `lines:`
and `anchor:`. `ANM-052` already cites L6, so both records now declare the
shared anchor; the quotes are on L28 and L47 respectively and do not overlap,
checked by opening both lines.

## `ANM-066`'s misfiled sentence, and `ANM-074`'s false absence

**`ANM-066`**: the sentence "The trade-off conclusion in this claim is contested
at the document by ANM-074, which is why the claim attributes it to these authors
rather than stating it." is deleted. `ANM-066`'s claim is a vertebrate
organ-splicing measurement in the project's reporting voice; it holds no
trade-off conclusion and attributes nothing. The note now records the removal and
where the sentence went. The deletion left a clean sentence join (checked for
double spaces, missing spaces after a full stop, and stray punctuation across
every changed field).

**`ANM-050`**: the sentence is placed here, with its `which is why` clause
dropped, because this claim already attributes the conclusion to its authors
rather than stating it, so the clause had nothing to explain. The kind 1 half is
anchored at `PMC6881472` L39 (`We believe that the observation prompting
Liscovitch-Brauer et al.'s[27] erroneous conclusion is caused by an
ascertainment bias`) with L94 resolving that reference to this record's own DOI;
the kind 2 rule — no chapter sentence may state the trade-off as established —
is marked as unpromotable.

**`ANM-074`**: the sentence asserting that no reply by `ANM-050`'s authors can be
read from this corpus is replaced. One can: a paper signed by three of those ten
name strings is held in full and is `ANM-052` and `ANM-053`. The replacement says
what that reply does and does not do, and I verified the negative half myself
rather than carrying the review's: at `PMC8382921` L50 the reply **grants** the
observation this record disputes the reading of — `Since conserved editing is
associated with a slower mutation rate in the vicinity of the editing sites
(Liscovitch-Brauer et al. 2017), we estimated the mutation rates based on
adenosines that are at >200 bp apart from any detected nonsynonymous editing
site` — and controls for it. A case-insensitive search of the whole dumped
document returns **zero** occurrences of `ascertain` and **zero** of `flank`;
its three occurrences of `bias` are a selection bias in ancestral inference at
L78, an editing-detection bias at L99 and a reference title at L144, and I
printed all three whole. The note scopes that as a limit on these reads and this
search, never as an absence.

## `ANM-075`'s falsified statement about the file

The note said this record and `ANM-076` to `ANM-080` are chapter 2's only
records from a vertebrate that is not a mammal. **It is wrong twice**, and the
second way is not in the review.

- The same research block added **seven** zebrafish records, `ANM-095` to
  `ANM-101` — the spastin, neflb and tardbpl cases. Zebrafish is a vertebrate
  and is not a mammal. (The review says "three zebrafish cases at ANM-095 to
  ANM-101", counting cases; there are seven records.)
- **`ANM-069`'s claim covers four mammal species and a bird.** I found this by
  scanning every one of the file's 210 records for vertebrate taxon names rather
  than only the ones in range, so even the comparative records in chapter 2 are
  not all mammalian.

The note now says these six are chapter 2's only records from a reptile, names
both exceptions, and forbids calling the turtle chapter 2's only non-mammalian
vertebrate. Verified in `research/02-animals.yml` itself and at `PMC7085901`
L53 for the record's own existing anchors.

## `ANM-037`'s missing Methods caveat, and `ANM-116`

The review calls this the block's most consequential note addition. `PMC6142364`
L117, read whole, closes: `It should be noted that comparisons among FIR,sp are
more susceptible to technical variability derived from library preparation than
those among FES,sp, since differences in the efficiency in poly(A)+ selection are
only expected to significantly affect FIR,sp estimates.` No record on this paper
carried it.

The two halves are kept apart, as the review asks:

- **kind 1, promoted to its own claim at `ANM-116`**, on `lines:
  L105,L107,L111,L117`, because the caveat is a fact in the paper with a line to
  anchor it. The claim also states the two detection rules that make the
  asymmetry legible: L105 defines the skipping rate over mappability-corrected
  reads on the E1–E2, E2–E3 and E1–E3 junctions with its read thresholds, L107
  builds for every intron one spliced junction and two junctions spanning the
  intron's ends, and L111 gives the matching retention thresholds. All four lines
  were printed whole in this pass. The audit quote is sliced out of L117, 19
  words. No other record in the file cites any of the four, checked record by
  record.
- **kind 3, kept in `ANM-037`'s note and not promoted.** L117 scopes its warning
  to comparisons *among the retention frequencies*, while `ANM-037`'s claim is a
  within-species ordering of retention against skipping repeated across species.
  What carries the caveat over is that the two quantities are counted off
  different read classes, which L105, L107 and L111 show and which L117 does not
  join up to the caveat. The note says that in so many words and says the chapter
  may carry the caveat in the book's own voice but may not attribute the bridge to
  either paper. **`ANM-116` says the same thing in its own note**, under WHAT THIS
  RECORD DOES NOT SAY, so a writer meeting either record first sees the limit.

**The depth equalisation at L117 is in `ANM-116`'s claim, not only in its note**
— 100 bins of 100 elements, each scored from 10,000 reads drawn at random, so read
depth is equalised across species by construction. It belongs in the claim because
a chapter 2 scope clause needs it and a writer working from the digest sees claims
first. The note says only that this is the part of the record bearing on the
comparison with chapter 3's evidence, that the comparison is `ANM-117`'s subject,
and that nothing here states it as a contradiction. An earlier draft of the note
called depth "the thing that distinguishes" the two surveys, which is a verdict no
line supports and the review expressly declines; that is gone.

## Chapter 2 against chapter 3 on class balance — `ANM-117`

The review's item 2 verdict is that the two surveys do not contradict each other
and that **rate against count is not the discriminator**. I did not take the
review's four-axis comparison into a record, because three of the four axes sit
in `PMC2397502`, which this pass did not open. What I did instead was test
whether the relation is anchorable inside one document, and it is.

`PMC6142364` L28, which `ANM-037` already cites, reports retention exceeding
skipping in all but one species, says this `challenges initial views of animal
transcriptomes as being dominated by ES`, and offers as a possible reason for the
disagreement that retained introns sit in weakly expressed transcripts and so go
undetected, `particularly in studies based on EST data [14, [15], 39]` — three
citation markers, counted off the line. **Reference 14, at L159, is chapter 3's
source**, and the identification is a match rather than an inference: that entry
prints DOI `10.1186/gb-2008-9-3-r50`, PMID `18321378` and PMCID `PMC2397502`,
and all three are the `doi`, `pmid` and `pmc_id` in `PMC2397502`'s own
`meta.json` — the field is `pmc_id`, which an uncapped re-read established after a
capped grep had let the record name it `pmcid`. `PMC2397502` is the source of
chapter 3's `PFO-426` and `PFO-427` under bibkey `mcguire2008crosskingdom`.

So `ANM-117` states, on `lines: L28,L159`, that the survey behind chapter 2's
ordering cites the study behind chapter 3's opposite ordering as an instance of
the evidence type whose detection limits it is explaining. The note carries the
kind 3 reading that follows — the two are therefore not independent measurements
of one quantity — and the kind 2 rule the briefs' precedent gives: neither
chapter may call the other wrong, neither may average them, and each needs a
scope clause naming its own evidence type.

**What `ANM-117` deliberately does not say**, stated in its own note because the
temptation is to claim more: it does not say which difference reverses the
ordering, and no line in this paper does. Everything on the expressed-sequence
side — element eligibility, the unspliced-EST inclusion choice, what counts as an
event, per-organism depth — is owed to a chapter 3 record and to a reciprocal
note on `PFO-427`, neither of which can be written in a block for
`research/02-animals.yml`. **None of the review's own arithmetic on
`PMC2397502`'s Table 3 is in any claim or note in this block.**

Adding L28 creates a shared anchor with `ANM-037`, declared on both; the quoted
spans are on L28 and L159 and do not overlap.

## `ANM-084` and `ANM-085`, the survivor scoping

`ANM-084`'s claim says `all of the A-isoform-depleted larvae **that survived to
burrow**`, and its note already explained that about a fifth died first — but
both rested on `PMC7736071` L57, which the record did not cite. Its `lines:` are
now `L55,L57,L58`. I added this rather than leaving it to a later pass because
`ANM-085` had just taken L57 and the two records would otherwise have carried the
same fact with only one of them anchored, and because L55, L57 and L58 were all
already printed whole in this pass.

The pair now shares L57, declared on both sides, with the quoted spans on L55 and
L59 and so non-overlapping. An earlier draft of this block claimed the
declaration was already carried on both sides while `ANM-084` still cited only
L55 and L58; that was wrong and the widening is what makes it true.

## The two animal-subset figures in the held drafts

Recorded here because the review asks for it and it is not a record change.
**`ANM-037` and `ANM-038` are right not to state how many of the 65 species are
animals, and I changed neither.** I opened L37 and L38 whole: L37 gives `20 out
of 23 animal species` and `15 out of 23 animals`, and L38, the Fig. 3 legend,
sets the floor — `only species with more than ten exons in all categories are
included`. So 23 is a restricted set and not a subtotal of 65. That 23 is the
*only* animal count anywhere in the document is the review's grep and not mine; I
did not re-run it, and I state it as the review's finding. **So the two animal-subset figures in
`research/drafts/ch02-animal-tree-2026-12-12.qmd` and
`research/drafts/ch02-worked-cases-2026-12-12.qmd` cannot be sourced to these
records**, and nothing in this block licenses them. What the lines support is
`ANM-038`'s 20 of 23 and 15 of 23, scoped to animals with enough skipping events
to test, and `ANM-037`'s all-but-one over 65 eukaryotes.

## Checks run

Run on a merged copy in this pass's scratch directory, against
`git show HEAD:research/02-animals.yml` as the base, with every gate's output
redirected to a file and read whole rather than piped.

- **`merge_blocks.py`**: 3 added, 20 replaced, **213 claims, 0 problems**, no
  refusal. Fields touched are exactly those listed above. Four new shared
  anchors appear and all four are declared on both sides with non-overlapping
  quoted spans: `PMC8382921 L6` (`ANM-052` quoting L47, `ANM-053` quoting L28),
  `PMC6142364 L32` (`ANM-036` quoting L32, `ANM-071` quoting L68),
  `PMC6142364 L28` (`ANM-037` quoting L28, `ANM-117` quoting L159) and
  `PMC7736071 L57` (`ANM-084` quoting L55, `ANM-085` quoting L59).
- **`verify_claims.py`**: **213 claims checked, 0 with problems.** So the three
  sliced quotes on `ANM-115`, `ANM-116` and `ANM-117` are byte-exact and the five
  widened line ranges still carry their quotes.
- **`check_claim_echo.py`** at 8 words: **0** claims reusing a stored quote (2
  exempt). It cannot see the `ANM-062` span, which is the point of that finding.
- **`check_claim_digits.py`**: 6 flags in the whole file, the same six the review
  reports (`DSC-023`, `CEL-005`, `CEL-028`, `SWI-018`, `SWI-028`, `SWI-036`),
  **none in range**. An earlier draft of `ANM-117` added a seventh: its claim
  said "At L28 those authors report...", and the gate flagged the `28`. That was
  right twice over — a claim should carry no line label, and the same draft also
  carried the year 2008 inside a claim whose `source.year` is 2018, which SCHEMA
  forbids. Both are gone; the claim now says "year" and names no line.
- **`check_review_leak.py`**: narrow mode returns 0, but it parsed **0
  quotations** out of the review, so that zero says nothing and is not offered as
  evidence. Strict mode run over `research/reviews/ch02/records` flags 22 fields —
  but that directory now holds this block and this hand-back, so it was partly
  matching my records against my own files. **Re-run against a directory holding
  only `REVIEW-2026-12-12.md`, it flags 10 fields, and the whole output was
  printed and read**: `ANM-037`, `ANM-040`, `ANM-051`, `ANM-071` (claim and note),
  `ANM-075`, `ANM-085`, `ANM-115` (claim and note) and `ANM-117`. Every one falls
  in the declared-benign categories below — SCHEMA boilerplate, a span crossing an
  edit boundary over the record's own prior wording, a name string, or
  `ANM-075`'s own replaced phrase. That mode's documentation says agreement with a
  reviewer's analysis is not a defect and the count is a reading list.
- **Word-diff of every changed claim against the base file**, printed and read
  word by word on the final block. Twelve claims changed; the other two whole
  records, `ANM-053` and `ANM-084`, carry their claims verbatim, which the diff
  confirms rather than assumes. All twelve diffs are the intended change and
  nothing else; no word was silently dropped. Two defects were caught this way and
  fixed: a grammatical slip in `ANM-085` (`a fifth of every larva`) and the
  dangling `so` that left its phenotype conclusion hanging off the mortality
  clause.
- **Shingle of every changed field at six and at eight words**, against the
  dumped corpus lines, against every stored quote in the file and against
  `REVIEW-2026-12-12.md`, with each record's prior wording subtracted so only
  text this pass wrote is tested. Results below.
- **Line audit, new labels only, on the final block.** Every document-and-line
  label that appears in a changed field and did not appear in that field before
  was bound to its document and diffed against this pass's log of lines printed
  whole. The first run returned seven; **five were real** — sentences in
  `ANM-050`'s and `ANM-074`'s notes that said "its L39", "its own L6", "at L78"
  without naming the document, so neither the audit nor a reader could tell which
  paper was meant. Those notes now name `PMC6881472` and `PMC8382921` explicitly
  at each label. The final run returns **none unverified**, and a second pass
  over every `evidence.lines` this block sends confirms every cited line was
  printed whole in this session.
- **Punctuation and join scan** over every changed field for double spaces, a
  full stop followed immediately by a capital, space before a comma and doubled
  full stops: clean.

### What the contamination check found, and the residue left

Fourteen fields had taken on wording that was not written from the lines, and all
fourteen were rewritten.

Six had converged on the review's **proposed replacement sentences**: `ANM-085`'s
claim, which had tracked the reviewer's sentence for more than twenty words,
`ANM-095`'s claim, `ANM-062`'s note sentence on the two denominators,
`ANM-072`'s note sentence on the association, and `ANM-037`'s and `ANM-116`'s
sentences on the L117 caveat, which had followed the review's proposed note
almost word for word.

Eight more reproduced the review's **analytical prose**: `so its own authors'
wording cannot be read`, `not found by those reads and that search`, `resolves
that reference to`, `a finding, a critique and a defence as three`, `as it is
everywhere else in this chapter`, `the two lines give the names in different
forms`, `consistent with the possibility`, and `it contains no trade-off
conclusion and it attributes nothing to anyone`. One of those, `consistent with
the possibility`, is `PMC8382921` L28's own wording reaching the record through
the review, which is exactly the route the briefs name.

A further three spans were **source wording** picked up at six words and rewritten
after the six-word run: `neural-enriched exons with sufficient read coverage` and
`no change in the 43 kDa band`, from `PMC8797185` L46 and `PMC3658164` L26, and
`initial views of animal transcriptomes as`, from `PMC6142364` L28 — that last
one inside a **claim**, which is where it would have mattered most.

**Residue left, declared.** At eight words, the overlap with the corpus is: the
five algae L68 names and **L68's ten-word exclusion list**, both in `ANM-071`'s
note; the four-name byline and the ten-name reference list, in `ANM-115`; and
`the E1–E2, E2–E3 and E1–E3 junctions`, in `ANM-116`'s note. At six words a DOI
string in `ANM-117`'s note and a six-word run of L68's list inside `ANM-071`'s
**claim** also appear; that claim run is clean at eight words, which is this
project's measured threshold, and it exists because the claim reproduces the
authors' list unresolved rather than repairing it. The exclusion list in the note
is the one deliberate source quotation in this block: it is marked and
attributed, it sits in a note and never in a claim, and it is there because the
parse ambiguity the note records turns on the exact wording. Everything else is a
name string, a species list, a junction label or an identifier that the finding
rests on and cannot be restated. Against the review, what remains is spans crossing an
edit boundary inside a claim, where both halves are the record's own prior
wording that the review quoted back (`ANM-040`, `ANM-051`, `ANM-054`, `ANM-071`),
the record ids and `ANM-075`'s own replaced phrase, factual count statements such
as `three of the four name strings`, and the SCHEMA boilerplate the briefs ask
for. Strict-mode `check_review_leak.py` flags 21 fields and every one falls in
those categories; that mode's own documentation says agreement with a reviewer's
analysis is not a defect and the count is a reading list, not a verdict.

## Where I disagreed with the review

1. **`ANM-071`.** I did not insert `other` into the exclusion list. L68 gives
   the list without it, so the insertion would be this project's repair spoken in
   the authors' voice and would leave the claim uncheckable against its line. The
   claim attributes the list and names the overlap instead. The review itself
   flags its own repair as a reading rather than a correction against the line,
   which is why it ranked the finding fifth.
2. **`ANM-071` again, in the other direction.** The review treats "*S. arctica*
   is a unicellular holozoan" as a step of its own, SCHEMA kind 3. It is not: L32
   states it, calling it `the ichthyosporean Sphaeroforma arctica` with `the
   highest FES,sp among unicellular holozoans`. So it is kind 1, it is in the
   claim rather than buried in a note, and `lines:` is widened to `L32,L68` with
   the reciprocal declaration on `ANM-036`.
3. **`ANM-054`.** I widened to `L8,L10,L25` and deliberately left out L12, which
   the review also names, because `ANM-055` cites L12 and L8 already carries the
   first-editome fact.
4. **`ANM-097`.** The review left the protein clause as possibly anchorable at
   the document's blot work, naming L38 and L64. I searched the dump for `blot`,
   `western` and `antibody`, printed all four hits, and found the paper's only
   antibodies are against tubulin and TDP-43. The clause cannot be anchored in
   this paper at all, so it is dropped outright and the note names all four lines,
   so no later pass goes looking.
5. **`ANM-115`.** The review's chain from L140's entry to `ANM-050` ran through
   `PMC6881472` L39 and L94. The PMID printed on L140 is identical to
   `51140398`'s own `meta.json` `pmid`, so the record anchors the identification
   inside one document and names the match rather than the inference.
6. **`ANM-075`.** The review's replacement names "the three zebrafish cases at
   ANM-095 to ANM-101". That is three cases and **seven records**, and the note
   it replaces is a statement about records, so the corrected note says seven.
   The review also missed the second falsification: `ANM-069`'s claim spans four
   mammal species **and a bird**, which I found by scanning all 210 records for
   vertebrate taxon names rather than only the ones in range.
7. **Item 2 of the review, on the class-balance conflict.** I did not take its
   four-axis comparison into a record, because three of the four axes are
   statements about `PMC2397502`, which this pass never opened; writing them from
   the review would have been exactly the copying the briefs forbid. Instead I
   tested whether the relation is anchorable inside `PMC6142364` alone, found that
   its own reference 14 is chapter 3's source, and wrote `ANM-117` on that. The
   review's arithmetic on `PMC2397502`'s Table 3 is in no claim or note here.
8. **`ANM-074`.** I did not take the review's grep on trust. I ran the search
   myself on the dumped document and printed all three `bias` lines; `ascertain`
   and `flank` return zero, as the review says. The note states the search and
   its scope rather than the conclusion alone.

## What I did not reach

Listed so nobody reports these as new. The review's line labels are sufficient
for a later pass; none of the items below was started, so there is no
half-written record anywhere.

1. **The expressed-sequence side of the chapter 2 against chapter 3
   comparison.** `ANM-117` lands the half of item 4 that is anchorable inside
   `PMC6142364`, and `ANM-116` lands this survey's own caveat and its depth
   equalisation. What is **not** written is anything about `PMC2397502` itself:
   this pass never opened it, so its element-eligibility rule, its unspliced-EST
   inclusion choice, what it counts as an event and its per-organism depth are
   all unrecorded here, and the review's arithmetic on its Table 3 is in no
   record. **Where that work belongs is now settled rather than left open.** I
   read `research/reviews/BOUNDARY-ch02-ch03.md`: it gives that survey's
   unicellular-to-animal boundary to chapter 3 and says chapter 3 must establish
   its own side of the mechanism or say it cannot. So the EST-side record and the
   reciprocal note on `PFO-427` belong in
   `research/03-plants-fungi-other.yml` — not "cannot be written", but *not
   written here*, because a block for `research/02-animals.yml` cannot carry a
   record in another file. `ANM-117`'s note says that in those terms. A later
   pass should dump `PMC2397502` and work from the ruling in
   `research/AGENT-BRIEFS.md` at "A contradiction between two chapters was two
   different quantities": the repair is a scope clause in each chapter, not a
   change to either number.
2. **The remaining 11 note-level amendments**: `ANM-039`, `ANM-043`, `ANM-046`,
   `ANM-058`, `ANM-060`, `ANM-064`, `ANM-070`, `ANM-081`, `ANM-083`, `ANM-088`,
   `ANM-104`. **Why I stopped here rather than continuing:** the brief's priority
   order put the 12 claim amendments, the cephalopod finding, the `ANM-066` chain,
   the class-balance record and the verbatim span ahead of these, all five are
   done, and the brief says not to start what cannot be finished. These eleven and
   the five widenings below are each a separate line to open and verify, and
   working them at the pace the earlier items took would have left some of them
   half-checked; a reported gap with the review's line labels intact is worth more
   than that. None of them was started, so there is no partial work anywhere.
   `ANM-088` additionally needs a fact about `research/ALLOCATION.md`, which is
   outside the corpus. Two of them are SCHEMA-kind misfilings that will send a
   promotion pass hunting for a line that does not exist — `ANM-058` and
   `ANM-070` both file this project's own judgement as kind 1 — so a later pass
   should take those two before the merely imprecise ones. `ANM-043`'s is a
   different shape: the paper gives its classifier's training set as 24 species
   in the body at L77 and as 22 in the Fig. 7 legend at L78, so the note needs to
   stop presenting 24 as unqualified. I did not open either line, so that is the
   review's finding and not mine.
3. **The remaining `lines:`/`anchor:` widenings**: `ANM-044` (L48), `ANM-047`
   (L87), `ANM-064` (L13), `ANM-088` (L194), `ANM-090` (L13). `ANM-053`,
   `ANM-054`, `ANM-071`, `ANM-084` and `ANM-085` are done. `ANM-047` is the
   sharpest of the five and is untouched: its cited line is a bare table row and
   both denominators in its claim are only in the header at L87. Each of these is
   a whole-record entry, not a patch, because `merge_blocks.py` treats an
   `evidence` key as a replacement.
4. **Three things a later pass is owed that are nobody's record.**
   `resolve_metadata.py` on the four `RESOLVE_FROM_DOI` sources (`51140398`,
   `83896468`, `83896466`, `83941447`); the `ALLOCATION.md` generator run that
   `ANM-088`'s note will claim has happened; and the one-bibkey-two-versions
   bibliography repair on `mitchell2025dungbeetlesexcascade`.

## For the orchestrator

The block is **not** marked `.merged` and has not been applied to
`research/02-animals.yml`. It merges cleanly onto `HEAD`'s version of that file
in the orders tested. The two new ids sit above the file's current maximum,
`ANM-114`, from the byline block merged earlier today; `ANM-115` and `ANM-116`
are allocated on top of it and nothing in this block reuses an id.

If another pass is also writing the `note:` of any record this block touches,
`merge_blocks.py` will refuse
unless one value contains the other verbatim; by the ruling in
`AGENT-BRIEFS.md`, the later pass should fold this block's note in whole and
append, not reconcile. Every note change in this block is an append to the
existing text except eight in-place edits — `ANM-066`'s deletion and sentence
replacements inside `ANM-051`, `ANM-054`, `ANM-059`, `ANM-071`, `ANM-074`,
`ANM-075` and `ANM-085` — and all twenty-one patched or replaced notes can collide
with another pass, not only the six named above. Treat the whole list of amended
ids as the collision surface.

**Merge it once.** The merge leaves a `.merged` marker beside the block and the
guard then refuses a second application, which is what you want; this pass tested
its merges only on copies in its own scratch directory, so no marker sits beside
the deliverable and the first real merge will work normally.
