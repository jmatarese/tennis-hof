# 0006: What to do with each flagged row

- **Status:** accepted
- **Date:** 2026-12-18
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-12-18 (pending teammate PR review)
- **Brief sections:** §8 "Data" (keep raw data and provenance; explicit missingness over invented proxies; a quality flag per variable), §11 (transparent missing-data treatment), §6 "Double counting" and "Robustness"; principles P1 (measure, don't assign) and P4 (a gap in our source is not a gap in history); issue #3
- **PR:** #17 (this decision); #18 (flag fix); register rows in #16

## Idea

`data.load` flags questionable rows and never drops them. This entry says
what the analysis does with each flag. One rule runs through all of them:
**measure what is known, leave missing what isn't, and record a task to find
it** (P1, P4). Nothing is filled in with a guess. Counts are from snapshot v1;
register rows are in [`../data-register.md`](../data-register.md).

Effect on the 16 stress-test players: no flag changes any of their match
results. Unknown endings touch three of them: Gerulaitis 1 of 776 matches,
Austin 2 of 477, Navratilova 1 of 1,726.

## Definitions

| Flag (register row) | Rows (ATP / WTA) | What we do | Augmentation |
|---|---|---|---|
| `flag_duplicate_key` (Q4) | 0 / 32 | **A bug in our flag, not in the data.** Match numbers restart every round, so the 32 rows were separate matches in different rounds. The key becomes tourney + round + match number (0 rows flagged). All rows kept | none (fixed in #18) |
| `flag_unknown_player` (Q2) | 90 / 0 | The known player's **result counts** (win or loss under 0005) and so does advancement. Measures built on the opponent (wins over top 10, Elo, strength of schedule) treat the opponent as **missing**: no assumed rating or rank | A9: identify the opponents |
| `flag_self_match` (Q1) | 3 / 1 | ATP "Unknown vs Unknown": counts for **no player** (no known player to credit). WTA row with a wrong id: excluded until the right id is found | A9 |
| `flag_bye` (Q3) | 2 / 0 | **Dropped** from the analysis: no match, no round won. The player's next match still records that they reached the next round | none |
| `flag_impossible_value` (Q5) | 2 / 24 | The bad value becomes **missing** (the raw value stays in the source column for provenance). The match result is unaffected | A10: correct from a source |
| `flag_conflicting_duplicate`, rankings (Q6) | 1,198 / 452 rows (760 player-weeks) | That player's rank that week is **missing**: not the better one, the worse one, an average, or the neighbouring week | A11: official archives |
| Malformed scores, repairable (Q14) | spreadsheet dates (9 WTA), sets run together | **Repaired only if exactly one reading is possible**; raw string kept beside it and every repair logged. Otherwise the score is missing | A3 |
| Unknown ending: `UNK`, `NA`, `&nbsp;`, empty (Q14, Q15) | 105 / 179 matches | The winner is known, so the match **counts as a result** (win / loss, advancement), flagged `ending unknown`. This fills the "unknown" row of the 0005 table | A3: find the real ending |

**Sensitivity check (planned, Brief §6):** every performance measure is also
computed without the `ending unknown` matches. We report how far each player
moves.

## Why (the statistical reasoning)

**Unknown opponents: measure what's known, don't impute the rest.** The win
happened, so dropping it would understate the winner's record, and the gap is
concentrated in 1968–80, so dropping would bias early careers in particular
(**selection bias**; the gap is in Sackmann, not in history, P4). Opponent
strength is unknown. Filling in an "average opponent" would be **single
imputation**: it invents a value and makes the data look more certain than it
is. Treating it as missing keeps the uncertainty visible, and the opponents
can be identified later from historical draws.

**Byes: avoid double counting.** Byes go to the top seeds, and seeds come from
the ranking. Crediting a bye as a round won would reward ranking a second time,
and ranking is already its own dimension (working paper, Ranking 20). That is
**double counting**: two measures carrying the same information, which shows
up as **multicollinearity** in a model. Sackmann records almost no byes (2
rows in all), so dropping them also makes the data consistent.

**Impossible values and conflicting ranks: missing, not guessed.** Taking the
better rank, the worse rank or the neighbouring week each assumes something we
haven't measured (P1). These rows are few, mostly 2019–26, and never in the top
10 (median gap between the two ranks: 349 places), so leaving them missing
costs almost nothing. They are corrected from official sources later.

**Score repairs: only where the reading is unique.** A spreadsheet that turned
`10-3` into `3-Oct` has one correct reading, so restoring it is measurement,
not assignment. A string like `6-36-3` might be `6-3 6-3` or `6-3 6-6 …`. If
more than one reading is possible, the score is missing.

**Unknown endings: count, flag, check.** The winner is known, so the result is
counted (Jake: "if they won then we need to count it somehow"). The risk: some
may be walkovers, which count for nothing in performance under 0005. Most are
probably ordinary completed matches, but that is not yet measured, so they're
flagged, checked with a sensitivity analysis and looked up (A3).

## Options considered

- **Duplicate key:** fix the flag (**chosen**; a bug, not a method choice).
- **Unknown players:** count the known player's result, opponent missing
  (**chosen**); leave the rows out of performance (rejected: selection bias
  against early careers); assume an average opponent (rejected: imputation, P1).
- **Byes:** treat as walkovers, i.e. advancement counts (rejected: double counts
  ranking); drop (**chosen**).
- **Impossible values:** missing (**chosen** now), corrected from sources later.
- **Conflicting ranks:** missing (**chosen**); better rank, worse rank,
  neighbouring weeks (rejected: assign a value, P1).
- **Malformed scores:** repair where the reading is unique (**chosen**);
  repair everything by best guess (rejected).
- **Unknown endings:** count as results, flagged (**chosen**); no result
  (rejected: throws away known winners); wait for draws before deciding
  (folded in as A3 plus the sensitivity check).

## Prediction (written before results; never edited afterwards)

Not an experiment. Expected: no stress-test player's career win % moves by
more than 0.4 points between including and excluding the `ending unknown`
matches (the worst case is Austin's 2 matches), and the other rules here
change no stress-test player's win–loss record.

## Result

Not applicable until features are built.

## Decision

Accepted by Jake Matarese on 2026-12-18. Final once a teammate approves the PR.
