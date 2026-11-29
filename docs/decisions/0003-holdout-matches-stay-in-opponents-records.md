# 0003: Matches against holdout players stay in their opponents' records

- **Status:** accepted
- **Date:** 2026-11-29
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-11-29 (pending teammate PR review)
- **Brief sections:** Brief §10 "out-of-sample or holdout validation"; amends decision 0001
- **PR:** (link once opened)

## Idea

Decision 0001 drops a match if *either* player is held out. Change that: a
match is dropped only from the held-out player's side. The non-holdout
opponent keeps it in their record, and it can feed opponent-strength and
field-strength measures. Held-out players' own records, features and scores
stay hidden, as before.

## Why (the statistical reasoning)

With the old rule, every non-holdout player loses each match whose opponent is
held out: 36% of all matches (231,274 of 361,571 kept). Sampras shows 826
matches instead of about 980. Which opponents are dropped is decided by a hash,
unrelated to how good they are (*missing completely at random*), so:

- **rates** (win %) stay roughly unbiased, just noisier;
- **counts** (titles, matches, wins over top-10 players) are biased downward
  by about 15–20% during design and jump back at the final evaluation. A cutoff
  tuned on counts during design would sit on the wrong scale. That's a
  **train/test distribution shift** the holdout itself would cause.

Opponent-strength measures make it worse. An Elo rating, or "how many top-10
players entered this event", needs the *whole* match network. Remove 20% of
players and every remaining rating is computed on a thinned, distorted
network.

The holdout exists to stop us tuning the method on particular players'
*outcomes* (their scores and Hall status). A held-out player appearing as
somebody's opponent doesn't reveal their score. **Leakage** remains small:
for example, a held-out player's results shape the Elo of the players they
faced. But we never see their own rating, rank or Hall status.

## Definitions

- Player-level features are computed on all matches. Holdout players' rows are
  then dropped from every output, table and plot (`df[~holdout.mark(df)]` on
  player-level tables).
- Match-level tables never show a held-out player's aggregate (their record,
  rating, titles). Event-level aggregates that include them (field size,
  number of top-10 entrants) are allowed.
- Salt, fraction and assignment from 0001 are unchanged.

## Options considered

- **Drop the match if either player is held out (0001 as written):** the
  strictest protection, but it biases counts and breaks opponent-strength
  measures.
- **Keep the match in the non-holdout player's record (chosen):** features
  computed during design are the same ones the final evaluation will use.
- **Recompute features without holdout players for design, with them at the
  end:** guarantees the shift above. Rejected.

## Prediction (written before results; never edited afterwards)

Not an experiment. Expected effect: stress-test players' match counts rise by
roughly 15–20% back to their real totals; win percentages change by about
±0.01.

## Result

Not applicable.

## Decision

Accepted by Jake Matarese on 2026-11-29; final once a teammate approves the PR.
AGENTS.md, `src/hof/holdout.py`, the `/idea` skill and decisions 0001/0002 are
updated to match.
