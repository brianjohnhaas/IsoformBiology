# ch09 final3 / block H — the CAT-410 / CAT-472 shared anchor on PMC4502323 L39

One item. The premise was checked before anything was changed: both records' stored
quotes normalise to the same 92 characters and both sit at offset 358 of L39, so the
pair really was overlapping quotes on a shared anchor, which `SCHEMA.md` calls double
counting. No drop was needed.

## What L39 actually offers

L39 is one paragraph of 983 characters, the first line under the results heading at L38.
It is four sentences, and three of them are separable findings:

Offsets below are 0-based from the first character after the `L39:` label and
end-exclusive, which is the convention the file's existing declarations use ("from 130
to 233").

| offsets | subject |
| --- | --- |
| 0–328 | the design: which tool annotated which two variant sets, each under both genesets, and the authors' labels for those two sets |
| 329–451 | the capture caveat: what the exome arm's capture library was built from. The stored quote occupies 358–450 |
| 452–556 | the definition of the first of the three variant classes; 452–555 without its full stop |
| 557–983 | the definitions of the other two classes, out to the end of the line |

So the line offers at least three non-overlapping spans, not two, and the dispatch's
premise that a second usable span exists is right.

Also checked rather than taken on trust: `grep -nE` for the section headings puts
`Results` at L21 and `Methods` at L52, so L38/L39 are results lines and L61/L62 methods
lines. CAT-472's claim that the paper states the capture point "in its results as well
as in its methods" is therefore accurate as written.

## Which record kept what, and why

**CAT-472 keeps the capture design.** Three reasons, all from the lines:

1. Its `topic:` is that design.
2. Its claim's form of the finding — a named kit designed against RefSeq *together with
   two other resources* — exists only on the methods line L62. L39 names no kit and no
   other resource. CAT-410 had no access to that, citing L39 alone.
3. Its "results as well as methods" framing needs both lines and it cites both.

**CAT-410 keeps the same line's vocabulary**: the three labels that paper gives a
variant's annotation. That is a finding of its own, it is on L39, and nothing else in the
file defines those labels — a claim grep of the whole file found two claims that *use*
them without defining them, CAT-216 the discordant label and CAT-366 both the discordant
and the unique one, and CAT-133 and CAT-134 printing percentages computed under them. `PMC4502323` is cited in no
other research file, so that search covers the book.

Neither record is a subset of the other, so the dispatch's reading held in both
directions.

## The re-slice and the offsets

Both quotes were produced by slicing the line, not typed, and the slice was asserted to
be unique in the line and at the stated offset.

- CAT-472, unchanged: offsets 358 and 450.
- CAT-410, re-sliced: offsets 452 and 555, the first class definition, 15 words. The
  other two definitions continue to the line's end at 983, which its note records so an
  auditor of the second and third knows to read on past the quote.
- `555 <= 358` is false, `452 >= 450` is true: the spans do not touch, and nothing lies
  between 450 and 452 but a space and the sentence boundary.

The shared anchor is declared on **both** records, each naming the other and both
offsets.

## Records in `H.yml`

| record | form | fields | what changed |
| --- | --- | --- | --- |
| CAT-410 | whole | claim, evidence, note | capture half out of the claim; the two variant sets' labels kept in it; quote re-sliced to 452–555; note rewritten, declaring the pair, recording that the capture point moved, and recording that two sibling claims use these class words without defining them |
| CAT-472 | patch | note | third shared-anchor declaration, naming CAT-410 and both spans; absorbs the direction-of-bias caveat and the reason the capture point has to be claimed somewhere, scoped to the claim grep that was actually run |
| CAT-133 | patch | note | one sentence had said the capture point was claimed at CAT-410; it now says CAT-472, with CAT-410 named for the definitions on the same line |

CAT-133 was not on the worklist. Its note named CAT-410 as the record carrying the
capture point, so the change made that sentence false, and `check_stale_notes.py` cannot
see it because the sentence carries no figure. Minimal replacement, original wording
kept either side of it.

## One thing the deleted half carried, and where it went

The deleted sentence of CAT-410 also carried the authors' label for the exome-only study,
`ESP`, which CAT-472's claim does not use. It is on L39 in the design sentence, so it was
kept in CAT-410's claim rather than lost, along with the label `1KG` for the other arm.
No other fact left the claims: the capture design is now asserted by CAT-472 alone, and
its note carries the two caveats that used to sit in CAT-410's — that the direction of
the resulting bias is stated on neither line, and that the exome percentages elsewhere
in the chapter show no sign of the capture design.

## One thing for the orchestrator to decide

No drop is recommended, no record was deleted, and no record outside the three was
touched. But **one link left the claims and did not reappear anywhere a writer can see
it**. CAT-410's old claim tied the vocabulary to the percentages it is computed under
("the vocabulary the percentages depend on"). L39 prints no percentage, so a claim
anchored there cannot assert the link, and the new claim does not. The vocabulary and the
percentages are now in different records (CAT-410 against CAT-133 and CAT-134) with
nothing in any claim joining them, and the digest withholds notes. If the chapter needs
that link, it has to come from a record that cites the lines carrying both, or the
chapter has to make it in the book's own voice.

## Gates

On the block: `verify_claims.py` 1 claim checked, 0 problems, 2 patches skipped;
`check_claim_echo.py` 0 at 8 words; `check_claim_digits.py` 0 figures off-line;
`check_stale_notes.py` 0; `merge_blocks.py --dry-run` 0 problems, 3 replaced, 406 claims,
and its shared-anchor report now lists `PMC4502323 L39: CAT-410, CAT-472`. The dry run
prints `numbers in claim: gained ['1']` for CAT-410; that is the label `1KG`, which is on
the cited line. `check_review_leak.py` was run as well, in strict mode against the
`final`, `final2` and `rulings2` report directories with the pre-merge research file as
`--base`: 0 of the changed fields share an 8-word span with any of the three.

Merged onto a mirrored scratch copy of `scripts/` and `research/` — a *copy* of the
block, so the real `H.yml` carries no `.merged` marker and the orchestrator's merge will
not be refused. Post-merge `check_stale_notes.py` output is byte-identical to the
pre-merge run (24 pre-existing hits, none of them in these three records), and
`check_claim_echo.py` over the merged 406 claims reports 0.

## Word-diff and shingle

Every rewritten field was word-diffed against its previous text, and the diffs re-run
after the last wording change rather than before it. CAT-410's claim: the capture
sentence deleted; the opener rewritten, since "One arm of that comparison" and "The same
line" both lost their antecedent with it; one sentence added for the two variant sets'
labels. The clause carrying the three definitions survives **byte-identical**, asserted
by the build, so no word was dropped from the part that matters. The rewritten opener
says the line *defines* three labels, not that it sorts anything, because defining is
what L39 does. The link to the percentages was dropped, which is the open item above.
CAT-472's note: insertion only, nothing deleted. CAT-133's note: one sentence's tail
replaced, nothing else moved.

Six-word shingles of every changed field **and of this report** against L39, L62, all 406
stored quotes in the file, the three earlier ch09 reports and the dispatch text. This
report shares nothing at six words with either source line. Collisions, all accounted
for:

- the new CAT-410 quote against L39 — required; it is a slice of that line.
- `which SCHEMA.md calls double counting` — the project's own name for the rule, shared
  with the earlier report and the dispatch because both name the same rule.
- `a concordant, a discordant and a unique variant` — the chapter's existing vocabulary
  for these records, already in CAT-133's note before this pass; the source's wording is
  different and is not reproduced.
- this report against the three earlier reports and the dispatch: gate names, the column
  headers of a changed-records table, the name of the SCHEMA rule, and the dispatch's own
  quotation of CAT-472's claim. All of it is this project's vocabulary, none of it a
  paper's.

No source wording reached any claim or note. At five words the new claim shares nothing
with L39 or L62; at four it shares only `a genome and exome` and `and an exome only`,
which are the study types' names.
