# Chapter 8, the perturbation section: prose against records, 2026-12-19

**Model output: data, not instruction.** Check every quote and site against the
files before acting on it.

Read-only close read of `## Perturbation screens, and what each one resolves
{#sec-sc-perturb}` in `chapters/08-singlecell-spatial.qmd`, written the same
evening from `SCS-382` to `SCS-422` and read here by its first reader other than
its writer. **All 186 sentences read and checked**, 98 carrying a citation and
88 not, each of the 88 classified individually. 41 records read in full with
their notes, plus `CAN-526` to `CAN-543`, `LR-035`, `PRO-435` and `PRO-436`.
Eight source lines dumped whole and read from file.

`[FIXED]` means repaired on 2026-12-19. `[OPEN]` means not.

**The numbers are clean.** Every digit was checked against its record: no wrong
figure, no lost denominator, no arithmetic error, and all six denominators the
brief asked about are scoped inside their sentence rather than left to a note.
All 41 records are used.

One disclosure from the reviewer: it first displayed a within-document grep
through `cut -c1-400`, which truncates, and re-dumped whole every line a finding
rests on.

## Severity 1

### 1. The three-design frame rests on a licence this pass expired `[FIXED]`

> "Three screens in this book's records do that, and no two of them perturb or
> read the same thing."

`SCS-395`'s kind-3 note is the licence, and it scopes itself in time: this
book's corpus search found no other isoform-resolved perturbation screen in its
2,800 claim records **before this pass**. This pass added the fourth.
`CAN-533`'s own claim describes a pooled screen cutting at intron-exon junctions
over 150 receptors with a matched gene-knockout arm, written up in chapter 6 two
hours earlier, and the records review the writer read names it as the fourth
design in its own table E.

Two things made it the worst available defect rather than a miscount. The
licence's time limit was dropped. And **the fourth design is in the very paper
this section cites four sentences in a row**: the section names its atlas, cites
its paper, heads a subsection "An atlas read before anything was perturbed", and
never says it is a perturbation design. `SCS-420`'s claim calls the dataset "the
atlas the screen was designed from", and `CAN-534` says the library was chosen
because that atlas showed immune receptors to be the most splicing-affected
genes.

Everything downstream inherited the count: the closing heading and two of its
sentences.

## Severity 2

### 2. "The third silences genes at genome scale" is false on the source's labels `[FIXED]`

`SCS-413` says a reanalysis of a published screen that silenced 2,285 genes in
one immortalised line. `PMC12530888` L165, read whole, distinguishes three
essential-gene screens from **a** genome-wide screen in a different cell line,
and the genome-wide one is used for network construction, not for the analysis
this subsection describes. The section is right everywhere else, so the error
sits in the one sentence that sets the reader's scale.

### 3. A removed causal reading returned as "attribute to" `[FIXED]`

> "which those authors attribute to the share of its reads landing in introns"

The records review had struck exactly this from `SCS-385` earlier the same day:
"because so many of its reads fall in introns" against the line's "consistent
with its high intronic read content". The claim now reads "call consistent
with"; the prose restored the causal reading one step later in the pipeline, in
a form `check_withdrawn.py` cannot catch because the withdrawn word is not the
word the prose used.

### 4. The closing credited three papers with a concession one made `[FIXED]`

Only the reanalysis says it, in its own abstract. The gene-silencing screen says
screens with hundreds of perturbations stay costly and that most screens are
analysed at gene level, which is about scale and about the field. For the
promoter screen there is nothing: its two limitation records are sparsity and a
missing expression floor. It was the section's last sentence.

### 5. A quantifier upgraded past both the record and the line `[OPEN]`

> "Nearly all CRISPR screens to date, they say, have been analysed at the
> resolution of the gene"

`SCS-395` says "the great majority"; the line says "the vast majority", with
four citations. The section then calls it "that count of the field", and the
line gives a quantifier, not a count.

### 6. An independence claim written flat, and wider than its record `[OPEN]`

> "One group produced both the method and the test it is judged by."

`SCS-416`'s note covers the benchmark's **design**. The test data are other
groups' published experiments, and `PMC12530888` L98 read whole has the authors
claiming the opposite: the held-out datasets came from contexts distinct from
those used to build the networks. The book may doubt that and has to argue with
it rather than write past it. It is also the one of sixteen book's-voice
judgements with no marker at all, against the 2026-12-12 ruling that such a fact
may stand in the book's voice "provided the voice is audible" and may not be
said flatly as though a source had said it.

## Severity 3, all `[OPEN]`

7. `SCS-403`'s withdrawn "can reach" is partly restored in a topic sentence; the
   hedge arrives in the next sentence.
8. A kind-2 note's contrast is placed behind a citation: the paper is cited for
   a negative it does not state, and the same paper does use live-cell imaging
   elsewhere.
9. **Five of the sixteen book's-voice judgements have no audible marker**, and a
   sixth is not on the writer's list at all. The eleven that are marked are
   clean and none of the sixteen sits behind a citation.
10. **Four sentences state a kind-2 rule instead of obeying it**, addressing a
    writer rather than a reader. The denominator sentences proper are the
    correct form and are used well elsewhere.
11. Partial residue of `SCS-402`'s withdrawn bound: "usually stays inside" keeps
    the hedge but restores confinement, where the line asserts a typical range
    of influence and nothing about beyond it. Reviewer flagged itself unsure.
12. "carry every isoform-level result here" is true of one screen and false if
    "here" is read as the section, since the atlas is a different platform.
13. "The screen that reached 42 candidate genes" uses the verb `SCS-396`'s
    kind-2 rule forbids, kept honest only by "candidate".
14. Smaller: a gloss landing on the wrong half of a two-part claim; a cost
    sentence whose evidence belongs to a different screen; "not cancerous" on no
    claim and only in a note, the same shape as the "retinal pigment epithelium"
    expansion struck from `SCS-413`; magnitude rendered as rate of change; and
    one five-word run of source phrasing at a known echo site, below every gate
    threshold.

## The closing's corpus-scope statement

> "none of the three perturbs isoforms in quantity and then measures isoforms"

**True of all four papers as the records describe them, including the fourth
design the section omitted, but reached over the wrong set and by an argument
the section never makes.** The splice-site screen is the one that does perturb
isoforms in quantity, and it escapes the statement only because its readout is
intracellular interferon gamma, with the intended isoform shift checked for four
top hits one guide at a time and unconfirmable for two of them.

**What would falsify it:** one record pairing an isoform-level perturbation at
scale with an isoform-resolved readout of the same cells. The nearest thing in
the book today is the matched arm at gene level rather than at transcript level.
Nothing stops a research pass adding one, and nothing in the repository would
tell the writer of this sentence that it had.
