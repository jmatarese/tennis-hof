# 0009: When a career counts as finished (eligibility)

- **Status:** accepted. Career end = last *significant* season, measured from the data; the exact definition is set before the full dataset is built. All matches count in the metrics (6b, tentative). Active players get a provisional score.
- **Date:** 2026-12-18
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-12-18 (pending teammate PR review)
- **Brief sections:** Brief §9 ("evaluate all eligible players under the same construct"), §6 "Peak vs longevity", §7 (don't penalize short careers twice), §11 (absolute/capped scoring); principles P1, P2; issue #6
- **PR:** (link once opened); register row Q35 and task A17 in #16

## The rule we approximate

The ITHF Player Category requires a player to be "not a significant factor on
the ATP or WTA tours within 5 calendar years prior to election" and "active as
a competitor within the last 20 years prior to consideration"
([eligibility page](https://www.tennisfame.com/hall-of-famers/eligibility-voting-process),
read 2026-12-18; a 2022 news page words it as "five years after they are no
longer a significant factor"). "Significant factor" is not defined. Our data
has no retirement dates (Q35).

A career end is used for two things, not for any performance measure: **who
gets a verdict** (finished careers) and **what "not inducted" means** in
evaluation (#7). A player eligible for a short time and not inducted is not a
"no" yet: that is **right-censoring**.

## Decisions

**6a. Career end = the last significant season, measured from the data**
(P1). Not the last match, not the last ranked week: a player who "just comes
out for the US Open after three years and then loses" (Jake) hasn't been a
significant factor. Candidate components, to be combined and fixed before the
full dataset is built:

- **ranking level:** e.g. last season inside the top 100 at some point (Jake:
  "I'm not sure you could be a Hall of Famer always being like 200th");
- **activity:** last season with at least N tour-level matches or events;
- **rating:** last season with an Elo-type rating above a threshold.

Requirements on the definition:

- **Same in every era.** Ranking lists are missing before Aug 1973 (ATP) and
  1984 (WTA; 0008), so a ranking-only rule fails for 1970s careers. A
  component that exists in every era (activity, rating from results) is
  needed, or a documented fallback.
- **Thresholds fixed in advance, with a sensitivity check** on neighbouring
  values (e.g. top 50 / 100 / 200; N = 10 / 20).
- **Hall-blind** (0002): chosen without looking at which players it makes
  eligible.
- Announced retirement dates (A17) are a check on the definition, not the
  definition.

**6b. Matches after the last significant season count in every metric
(tentative).** The career end decides *when* a player is judged (the
eligibility clock), not *which matches* are measured. Jake: "a holistic
approach: if your peak (whether it was 15 years or 2 years) was significant
enough, then a few comeback matches at the end shouldn't wash it out", and P2
keeps every match. So:

- every match counts, as 0005 already has losses counting;
- matches after the career end are **flagged** `after_career_end`, and a
  **sensitivity check** reports how far each player moves without them;
- **requirement for #10:** the metrics should be built so a short tail can't
  wash out a peak (e.g. peak windows, capped scoring). A metric where it can is
  a design problem in the metric, not a reason to drop matches.

Considered: stopping career measures at the career end (rejected for now: it
drops mainly losses chosen *because* the player was declining, which is
**selection bias**, and it is asymmetric, since early-career matches before a
player was significant would stay in). Revisit with the team if the
sensitivity check shows large moves.

**6c. Active players get a provisional score**, labelled "career in
progress". Whether and how they enter calibration or validation is decided in
#7 (their outcome is censored).

## Evidence (snapshot v1, non-holdout)

Of 682 players with 200+ tour-level matches whose last match was by 2020,
132 (19%) played 3+ years after their last top-100 season and 50 (7%) 5+
years. Stress tests, last match vs last top-100 season: Muster 2011 vs 1999;
Navratilova 2005 vs 1994; del Potro 2022 vs 2019; Austin's last 20-match
season is 1983, last match 1994. About 100 players with 200+ matches played in
2026 (active).

## Options considered

- **6a:** last match (placeholder; rejected: farewells and comebacks shift the
  end by up to 12 years); last ranked week (rejected: same problem); last
  significant season measured from data (**chosen**); announced retirement
  dates (kept as a check, A17).
- **6b:** count everything with the tail flagged (**chosen, tentative**); stop
  career measures at the career end (rejected for now, see above).
- **6c:** exclude active players; score provisionally (**chosen**); score like
  everyone else.

## Prediction (written before results; never edited afterwards)

Not an experiment. Expected: for most players the measured career end falls
within two years of the last match; for the comeback cases above it falls 3–12
years earlier. Expected for 6b: dropping post-career matches raises career
win % by under 1 point for most players and by more for Muster and
Navratilova.

## Result

Not applicable until features are built.

## Decision

6a (approach), 6b (tentative) and 6c accepted by Jake Matarese on
2026-12-18; the exact 6a definition is fixed before the full dataset is built.
Final once a teammate approves the PR.
