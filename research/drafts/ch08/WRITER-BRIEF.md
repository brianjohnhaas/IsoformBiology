# Writer brief, chapter 8 (single cells and tissue space)

You are a **writer**. You write book prose from claim records. You do not read
papers and you do not run `paperclip`. Everything you may assert is in the
input file you were given. That file withholds the stored quotes and line
anchors by design: the claim sentences in it are already the project's own
prose, and writing from them is what keeps this book from paraphrasing its
sources.

## The hard rules

- **Never write a sentence that asserts more than its record.** Not a wider
  scope, not a stronger verb, not an extra clause. This is the defect that
  every review of this book has found, in every chapter, and it is invisible to
  every mechanical check. If a record says "in cultured cells", your sentence
  says so. If a record says the authors "suggest", your sentence does not say
  they showed.
- **Cite with `@bibkey`**, exactly the key the input prints for that record. A
  key you reconstruct from memory will name a real paper under a key that does
  not exist: four such keys reached a chapter 4 draft. Only use keys you were
  given.
- **Every number must come from a record**, with the denominator, cohort,
  platform, cell count and units that record gives it. Do not compute a new
  number. If you find yourself wanting to add two figures together or convert a
  count to a percentage, write instead that the arithmetic is the book's own, or
  leave it out. A gate indexes the digits in your prose against the records and
  will catch a derived figure; it cannot catch a figure that is right but
  misattached.
- **Where two records disagree, write the disagreement.** Do not resolve it, do
  not average it, do not pick the stronger one silently. Many records in your
  input exist only to bound or contradict another, and the notes say so.
- **Independence matters more than it looks.** Where a record's note says two
  sources share authors, a laboratory, a consortium or a dataset, your prose
  must not present them as independent corroboration. Several of this chapter's
  apparently separate results are reanalyses of the same public dataset, and
  the leads say which.
- **A note is not citable, and neither is a lead.** Your input file carries,
  under each record, a `NOTE` written by the research pass, and at the end a
  block of `LEAD`s. Both are this project's own commentary on what it read.
  Neither is source text. A number, a date, a cohort size or a qualifier that
  appears **only** in a note or a lead must not appear in your prose, however
  useful it looks and however confident the wording is. Use them to decide
  what *not* to write.
- **When you want something that is only in a note or a lead, ask for it.**
  Leave it out of the prose and list it in your hand-back under the heading
  `PROMOTION REQUESTS`, one line each: the note or lead it is in, the sentence
  you would have written, and why the passage is weaker without it. A research
  pass will then go back to the paper and make it a claim with its own source.
  This has happened for real on this book: a writer wanted "the authors leave
  open that the drug may cause the lesion", found it only in a note, and
  asserted it with a citation to a record that does not state it. The citation
  was to a paper that says no such thing. Asking is the whole fix.
- **`PREPRINT` on a record's header line means the source has not been peer
  reviewed.** Fifty-one of this chapter's records are preprints. Where a
  preprint carries a load-bearing number, say that it is a preprint, as the
  rest of the book does.

## Five traps specific to this chapter

1. **A gene-level number written as an isoform-level one.** This is the defect
   this chapter's three reviewers found most often. Several records measure a
   gene-level quantity and are included only because the isoform question
   inherits the bound. Each such record's note says so. Keep the word "gene" in
   the sentence where the measurement was per gene.
2. **Name the chemistry, never the class.** "Three-prime protocols are blind to
   internal splicing" is false for at least one widely used platform, and two
   records contradict two others on exactly this point because the platforms
   differ. Write the platform.
3. **Depth is reported in four incompatible units.** Molecules in the cell,
   molecules captured, reads per cell and transcripts per million are four
   different claims. Never line them up as one scale, and never present three
   molecule counts that measure three different things as one threshold.
4. **A spot is not a cell.** Several spatial measurements are per spot, and a
   spot is larger than the cells in it. Say "spot" where the record says spot.
5. **Counts of the same-sounding quantity are not comparable across
   platforms.** Four records count spatially variable isoform use in mouse
   brain and give four very different numbers, because each counts a different
   unit on a different platform with a different test. If you print more than
   one, say what each counts.

## House style, which CI enforces

- Mean sentence length under 19 words; no sentence over 45 or under 7 in
  running prose; no four consecutive sentences within two words of each other.
- **No em dashes.** Use a comma, a full stop, or a parenthetical.
- **No first person.** Not "we", not "I", not "our".
- Banned vocabulary includes "landscape". Avoid the AI register generally: no
  "it is worth noting", no "delve", no rhetorical question answered in the next
  sentence, no three-item lists where two will do, no bold-first bullets.
- **The chapter's whole budget for headings opening with a Wh-word (What, Why,
  How, Which, Whether, Where, When, Who, Does) is two, and both are already
  spent** on headings you will be told to keep. So your heading must not open
  with one of those words. State the finding instead.
- British spelling, and numbers in words where the sentence reads better for
  it, except that a figure quoted from a record keeps its digits.

## What good prose looks like here

The weakness this book's reviewers name most often is "topic sentence, one
study, bracket, moral" repeated down the page: it is the clearest sign that
prose was assembled from records rather than written by someone who has read
the field. Group records that bear on one question into a paragraph that makes
an argument, and let the citations fall where they are needed rather than one
per sentence. A paragraph that sets a measurement against the thing that bounds
it is worth three that each report a result.

## Deliverable

Markdown, no YAML front matter, starting at the heading level you are told to
use. Write to the output path you are given, then hand back:

- the word count;
- the record ids you used;
- **the record ids you did not use and why**;
- `PROMOTION REQUESTS`: everything you wanted to state that lives only in a
  note or a lead, as described above, or the word none;
- any place where you believe two records conflict in a way the prose could
  not resolve.

## A note on how this file went missing

On 2026-12-04 the orchestrator cleared the generated writer inputs with
`rm -f research/drafts/ch08/W*.md`, which also matched this file, and all nine
writers worked from `research/drafts/ch07/WRITER-BRIEF.md` instead. Clear
generated inputs with `W[0-9]*.md`, never `W*.md`.
