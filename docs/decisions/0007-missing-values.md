# 0007: Missing values: surfaces, birth dates, ranking points

- **Status:** accepted (points normalisation method deferred to #10)
- **Date:** 2026-12-18
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-12-18 (pending teammate PR review)
- **Brief sections:** §8 "Data" (explicit missingness over invented proxies), §6 "Historical comparability" and "Ranking depends on contemporaries", §7 (measure accomplishments), §11; principles P1, P4, P5; issue #4
- **PR:** #17; register rows Q9–Q11, Q28–Q29, A12–A14 in #16

## Idea

**Augment first; the rules below are the fallback** (principle P5). For each
variable we first try to recover the real values from documented sources. Only
what can't be recovered falls back to these rules.

The fallback is **available-case analysis**: a match or player with a missing
value counts in every measure that doesn't need it and is left out of the
measures that do. Every measure is reported with the number of matches (or
weeks) it rests on.

## Definitions

| Variable | Missing (v1) | Augment first | Fallback |
|---|---|---|---|
| Surface (Q9) | 7,887 matches at 1,002 whole events, almost all 1968–85 | A12: look up surface (and indoor/outdoor) in tournament records | The match counts everywhere except surface measures. Not copied from the same event's other years (venues changed surfaces) |
| Birth date (Q10) | 3,845 of 12,437 players with a tour-level match; 18 with 50+ matches; 0 ever in the top 10 | A13: low priority (no measure uses age) | Kept as player metadata; **no measure uses age** |
| Ranking points (Q11, Q29) | All ATP weeks 1973–89, ~10% 1990–98; WTA 1984–86 | A14: official historical points from ATP/WTA archives | Points are used only **normalised within each ranking week**; weeks without points are missing for points measures. Rank measures are unaffected |

## Why (the statistical reasoning)

**Available-case analysis, not listwise deletion.** Dropping a match because
its surface is unknown would remove it from win %, Elo and titles too, though
none of them needs the surface. That throws away information and biases early
careers, where the gaps are (**selection bias**). The cost of available-case
analysis is that measures rest on different sample sizes, so each one reports
its count.

**Surface gaps may not be random.** They are whole events, mostly small UK
and US events of the 1970s–80s, many probably on grass. If so, a 1970s
player's surface split is missing the very surface it's about: **missing not
at random (MNAR)**, which no fallback rule can fix. That's why augmentation
comes first, and why surface measures for 1968–85 careers carry their match
count. Copying the surface from another year would be single imputation, and
an assignment (P1).

**Age is not performance.** Jake: "I'm not sure peaking at 19 matters more
than at 30; it's about performance only." The Brief asks whether *actual
competitive achievements* meet a Hall standard (§1, §7). How old a player was
when they achieved something is not an achievement, so no measure rewards or
discounts age. Birth dates stay in the data as metadata (for description, and
for the audit to check), and because no measure uses them, their gaps don't
matter for the method.

**Raw points are not comparable across eras.** The systems changed: the ATP
No. 1's median points jump from ~6,600 (2008) to ~11,000 (2009, new points
table); the WTA No. 1 had ~300 points in 1990–95 under an average-based
system. A raw-points measure would mostly measure which system was in force.
That is a failure of **measurement invariance**. Normalising within each week
compares each player only with their contemporaries under the same system
(Brief §6, "ranking depends on contemporaries"). Unlike rank, normalised
points keep *how far ahead* a player was, which rank throws away (No. 1 by a
little and No. 1 by double the points both read "1").

## Options considered

- **Surface:** (i) missing (fallback, **chosen**); (ii) copy from the event's
  other years (rejected: assignment, venues changed surfaces); (iii) look up
  (A12, **chosen, first**).
- **Birth dates:** look up and use age-based measures (age at peak, early
  success) (rejected: age is not an achievement); keep as metadata only
  (**chosen**).
- **Ranking points:** (i) rank only, no points (not chosen: loses the margin
  between players); (ii) normalise within week (**chosen**); (iii) find the
  official historical points (A14, **chosen, first**); (iv) recompute old points
  from match results with one fixed rule (not chosen: applies a later system to
  the past, P1).

## Deferred to #10: how to normalise points

Jake: "maybe the gaps between players or some other normalising metric".
Candidates, all computed within one ranking week:

- **share of the No. 1's points** (`points / points of No. 1`);
- **share of a fixed group's total** (e.g. the top 100);
- **standardised log points** (z-score of `log(points)` in that week);
- **gap measures**: the margin to the next player, or the No. 1's margin over
  No. 2, which measures dominance directly.

What they share: each removes the *scale* of a points system. None removes
changes in its *structure* (how many events count, how much majors are worth
relative to other events). The audit checks how much the structure changed.

## Prediction (written before results; never edited afterwards)

Not an experiment. Expected: no stress-test player loses any match from a
non-surface measure under these rules; normalised points are missing for
Gerulaitis and Gottfried entirely and for most of McEnroe's and Evert's
ranked weeks unless A14 finds the official points.

## Result

Not applicable until features are built.

## Decision

Accepted by Jake Matarese on 2026-12-18; points normalisation method deferred
to #10. Final once a teammate approves the PR.
