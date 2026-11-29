# 0002: Don't compare inductees with non-inductees while designing

- **Status:** accepted
- **Date:** 2026-11-28
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese (before teammates were active; open to team review)
- **Brief sections:** Brief §8 (Hall status as validation metadata, hidden from blind construction), §11 guardrails, §13 phase order; Working Paper §2
- **PR:** (this PR)

## Idea

Until the pre-registration memo is merged, look at the data in general
(counts, coverage, gaps, distributions) but not split by Hall status. No
statistic of the form "inductees vs non-inductees", and no checking whether a
candidate definition moves inductees up or down.

## Why (the statistical reasoning)

If we can see that, say, counting walkovers pushes inductees up the rankings,
we can't unsee it. Our "neutral" definitions then drift toward reproducing past
votes, which the brief says is not the goal. That's **information leakage**
(also called target leakage): information about the outcome sneaks into
choices that should have been made without it. **Blinding** is the standard
defense, as in blinded clinical trials, where analysts fix the analysis before
seeing which group is which.

## Definitions

- Allowed: descriptive statistics on all non-holdout players together; counts
  of inductees (e.g. "how many inductees played before 1973") without their
  performance; looking at the 16 pre-specified stress-test players, which the
  brief names on purpose.
- Not allowed until the memo is merged: any performance statistic grouped,
  coloured or sorted by Hall status; any check of how a candidate definition
  affects inductees as a group.
- Holdout players are excluded from everything (decision 0001; their matches
  still count for their opponents, decision 0003).

## Options considered

- **Blind until the memo (chosen):** matches the brief's phase order.
- **No blinding:** simpler, but every definition would be open to the leakage
  above.
- **Blind until the very end:** impossible, since evaluation needs Hall status.

## Prediction (written before results; never edited afterwards)

Not an experiment; no prediction.

## Result

Not applicable.

## Decision

Accepted. Ends when the pre-registration memo is merged; after that, Hall
status is used for evaluation only, as the brief says.
