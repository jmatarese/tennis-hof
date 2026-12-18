# Decision log

One short file per idea, decision or experiment, named
`NNNN-short-title.md` (`0001-peak-window-length.md`). Copy
[`TEMPLATE.md`](TEMPLATE.md) to start one, or run `/idea` in Claude Code and
the agent writes it with you.

## Why we keep it

The brief asks us to write down hypotheses, definitions and stress tests
*before* we look at results (Brief §11, §13.4). Git timestamps every commit, so
an entry committed before its results were run is proof that it really was
decided beforehand. That's the same idea as a scientific pre-registration.

It matters statistically. If you try many specifications and keep only the
one that looks best, the result looks stronger than it is. That's the "garden
of forking paths" (Gelman & Loken), the modeling version of p-hacking. A log
that also records the ideas we *rejected* shows how many paths we tried, so
readers (and we) can judge the results honestly.

It also answers "why did we do it this way?" months later, when the paper is
being written.

General principles that several decisions apply (e.g. "measure, don't
assign") live in [`../principles.md`](../principles.md); data problems and
planned additions in [`../data-register.md`](../data-register.md).

## Status values

- **proposed**: written down, prediction recorded, not yet tested.
- **tested**: results are in (filled in under *Result*).
- **accepted**: the team agreed to keep it (merged).
- **rejected**: tested or discussed and not kept. Say why. Keep the file.
- **superseded by NNNN**: replaced by a later decision.

## Rules

1. Commit the entry (with its prediction) **before** running the comparison.
2. After results, add to *Result*. Never edit the *Prediction* section.
3. Team decisions name who agreed (`Decided by:`), usually via the PR approval.
