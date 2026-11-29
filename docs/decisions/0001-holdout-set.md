# 0001: A locked holdout set of players

- **Status:** accepted
- **Date:** 2026-11-28
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese (before teammates were active; open to team review)
- **Brief sections:** Brief §10 "out-of-sample or holdout validation", §11 guardrails; Working Paper §10
- **PR:** (this PR)

## Idea

Set aside about 20% of players now, before anyone explores the data, and don't
look at them until the final evaluation. The finished method is then tested on
players nobody saw while designing it.

## Why (the statistical reasoning)

Every choice we make while looking at players (a definition, a window, a
weight) quietly fits the method to *those* players. That's **overfitting**,
and it happens through human choices as much as through model fitting. A model
judged on the same players it was built around will look better than it is.

A **holdout set** gives an honest estimate of how the method does on new
players. It only works if it stays untouched: once anyone has looked at a
held-out player's results while making choices, that player is no longer a
fair test. That protection can't be recovered, so the holdout has to be fixed
before data exploration starts.

## Definitions

- Unit: a player, keyed by `(tour, player_id)` (ATP and WTA reuse ids).
- Assignment: `sha256("tennis-hof holdout v1, 2026-11-28|<tour>|<player_id>")`,
  first 16 hex digits read as a number in [0, 1). Below 0.20 means holdout.
  Code: `src/hof/holdout.py`.
- The 16 pre-specified stress-test players (`data/stress_tests.csv`) are never
  held out. We look at them on purpose while designing.
- The salt and the 20% are fixed. Never change them to get a "nicer" split.

## Options considered

- **Random by hashed player id (chosen):** no person picks anyone; it can't
  change; it works for whatever population we define later; new players are
  assigned automatically. Hashing (instead of a random draw from a list) is
  what makes it independent of the population definition, which isn't decided
  yet (issues #1, #6).
- **Most recent careers:** mimics real use (judging new candidates), but many
  recent players haven't been voted on, so their Hall status is censored. That
  makes it a weak test.
- **Both:** splits an already small set of inductees across two groups.
- **Size:** 20% chosen over 10% (final test too noisy: one player flipping
  moves accuracy about 10 points) and 30% (less data to design on).
- **Stratifying** by Hall status (forcing exactly 20% of inductees into the
  holdout) was not possible with hashing, and isn't needed for a population
  this large.

## Prediction (written before results; never edited afterwards)

About 20% of players and roughly 17 ± 4 of the 84 inductees who are not stress
tests land in the holdout.

## Result

- ATP: 13,279 of 66,912 players held out (19.8%). WTA: 14,258 of 70,571 (20.2%).
- Inductees: 15 of 94 held out (6 ATP, 9 WTA). 10 inductees are stress tests
  and can't be held out, so 15 of 84 eligible (17.9%). Within normal chance
  variation (binomial sd ≈ 3.7), so not re-rolled.
- Only counts were looked at, never performance.

## Decision

Accepted.

**Rules from now on:** every analysis drops holdout players
(`df[~holdout.mark(df)]`; for matches, check both `winner_id` and `loser_id`)
until the team agrees the method is final. Then it is run once on the holdout
and the result is reported whatever it is. The current placeholder pipeline
(#10) doesn't apply this yet. The method that replaces it must.

**Amended by 0003 (2026-11-29):** a match is no longer dropped when only the
opponent is held out. It stays in the non-holdout player's record and in
opponent/field-strength measures; holdout players' own results stay hidden.
