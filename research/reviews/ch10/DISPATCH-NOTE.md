# A dispatch error in this review, and why it did no harm

Seven reviewers were sent at chapter 10's 355 records on 2026-12-05, one per id
block, and two of them were pointed at the wrong section of
`research/reviews/notes-ch10.md`.

**The error was in principle, not in detail.** That file is organised by the
research agent who wrote each section, and each agent worked a *topic* rather
than an id range. So the sections span the file: one covers VAR-012 to VAR-219,
another VAR-027 to VAR-327, another VAR-033 to VAR-452. There is no mapping from
section to block to get right, and assigning one section per block was the wrong
shape of instruction.

| reviewer | section named | that section actually covers |
|---|---|---|
| VAR-001..036 | none | correct by default |
| VAR-101..159 | agent B | VAR-012..219, so correct |
| VAR-161..219 | agent B's headings | VAR-012..219, so correct |
| **VAR-221..274** | **agent D** | **VAR-027..327; this block's own is agent C** |
| **VAR-281..327** | **agent A** | **VAR-101..157; this block's own is agent D** |
| VAR-341..385 | none | correct by default |
| VAR-401..455 | none | correct by default |

**Both affected reviewers caught it and did both jobs.** One said in terms that
its block was heritability and TWAS material while the section it was given was
clinical classification, that it had not silently picked one, and then verified
its own block's checklist *and* the named section's items anyway. The other
opened by noting that its records "are agent D's clinical-classification
material, not agent A's", reviewed all 47, and reported the named section's four
items as a separate bounded part.

So nothing was missed and nothing was double-counted. The reason to record it is
that the reviewers' habit of checking a premise before obeying it is what made
my error free, and that habit is in the brief because it has repeatedly been the
thing that saved a pass on this project.

**For the next chapter:** tell a reviewer to read the whole notes file and
verify whatever touches its records, and do not try to assign sections. The
three reviewers given no section at all were the ones with no instruction to get
wrong.
