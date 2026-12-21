# 0008: Historical coverage: 1968–71, careers before rankings, pre-Open careers

- **Status:** accepted in part. 1968–71 is decided after the data audit, using criteria written down before the audit runs. The ranking fallback (5b) is flagged for team discussion. Weeks between lists (5c) wait for the audit.
- **Date:** 2026-12-18
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-12-18 (pending teammate PR review)
- **Brief sections:** Brief §2 (the 1968–71 data-availability breakpoint, "determined by the research team after a data audit rather than assumed in advance"), §9 (integrate 1968–71 or treat it separately), §13 step 3 (data audit), §8 (data-coverage period flag); Working Paper §9 (pre-Open careers in "a dedicated historical validation analysis"); principles P1, P4, P5; issue #5
- **PR:** (link once opened); register rows Q12, Q13, Q31–Q34, A4, A5, A15, A16 in #16

## Idea

Three questions, each handled differently:

- **5a. 1968–71: decide after the audit.** The pass/fail criteria are written
  down *before* the audit runs, so the result can't shape them.
- **5b. Ranking measures for careers before the ranking lists:** augment
  first (P5); the fallback is flagged for team discussion.
- **5c. Weeks between early ATP lists** (1973–89): wait for the audit and
  augmentation.
- **5d. Pre-Open careers:** Open Era measures count results from 1968 on
  only. Earlier careers (e.g. Connolly; Court's 13 pre-1968 majors) go in the
  separate historical validation (Working Paper §9, issue #9), with missing
  modern variables left missing.

## Why (the statistical reasoning)

**Two reasons a period can differ, kept apart.** Jake: part of it is "the
normalization and weight put on tournaments", part is "availability of
information then vs now".

- *Competitive structure* (weaker or split fields, different events) is a
  difference in **what happened**. It's handled by measuring field strength
  (0004, P1), not by treating the years separately.
- *Data availability* (incomplete draws, missing rankings) is a difference in
  **what we can see**. That's what the audit measures.

**Why pre-register the 1968–71 criteria.** If we look at the audit first and
then choose the criteria, we could, without meaning to, pick the version that
makes favoured players look right (the **garden of forking paths**). Writing
the criteria first makes the audit a real test.

**Why the ranking gap matters (5b).** In our data, most of the top careers of
three stress tests come before the first WTA list: Austin 93% of matches,
Evert 71% (15 majors), Navratilova 56% (8 majors). Those missing weeks are
disproportionately No. 1 weeks of the best 1970s players: **missing not at
random**. Leaving them missing would understate exactly these players. So
augmentation (A4: WTA 1975–83 official rankings; A16: year-end lists for
1968–72) comes first.

## Criteria for integrating 1968–71 (to be set before the audit runs)

Not yet set. Draft candidates, for Jake and the team to fix or replace:

1. **Draw completeness:** at least X% of top-level events have complete
   draws once byes are separated from missing matches (Q31, A15).
2. **Opponents identified:** at least X% of matches name both players (Q2).
3. **Field strength measurable:** the 0004 field-strength measure can be
   computed for the majors and the biggest events of each year.
4. **Accuracy:** in the random check (step 2 below), the
   augmented results agree with an independent source in at least X% of
   matches.

If a criterion fails, 1968–71 is treated separately (e.g. reduced
comparability with a sensitivity analysis), not dropped (P2).

**The criteria are judged after augmentation (added 2026-12-21, Jake).** The
audit has two steps:

1. **Augment as much as possible** (P5), working from the data register's
   list of known problems (Q1–Q38) and sources to find (A1–A17) and the
   reference rates below. These already say where the data is weak, so no
   separate scouting round is run first.
2. **Random check** (this is the Brief §13 step 3 "data audit on a small
   diverse sample"): 25–30 players drawn **at random** (stratified by era so
   1968–71 is well represented; holdout players excluded, 0001). Their
   *augmented* records are checked against independent sources. Internal
   checks can find gaps but not wrong results (a match recorded the wrong way
   round); only an outside source can. A random sample gives an unbiased error
   rate with a confidence interval (**random vs purposive sampling**). The
   criteria above are judged here.

If a period fails, it is flagged and treated separately with a sensitivity
analysis (above); we don't loop back, except for a cheap, obvious fix the
check reveals, which is logged.

So 1968–71 is judged on the best data we could build, not on Sackmann's
files as they stand. Sackmann's data is one source, not the reference.

**Reference rates for setting the thresholds** (snapshot v1, all players,
tour-level, byes and Davis Cup excluded; internal consistency only, so a
missing whole event or missing first-round matches can't show up here):

| % | 1967–71 | 1970s | 1980s | 1990s | 2000s | 2010s | 2020s |
|---|---|---|---|---|---|---|---|
| Draws complete, ATP (every round after the first full) | 93.7 | 98.5 | 99.0 | 100 | 100 | 100 | 99.0 |
| Draws complete, WTA | 84.1 | 89.7 | 97.5 | 99.5 | 99.8 | 99.8 | 99.1 |
| Both opponents named, ATP / WTA | 99.5 / 100 | 100 / 100 | 100 / 100 | 100 | 100 | 100 | 100 |
| Surface known, ATP / WTA | 94.8 / 97.0 | 96.3 / 91.3 | 100 / 92.3 | 100 | 100 | 100 | 100 |
| Ranks at match time, ATP / WTA | 0 / 0 | 40 / 0 | 73 / 39 | 98.5 / 97.0 | 99.6 / 98.9 | 99.7 / 99.6 | 99.7 / 99.5 |

The benchmark era (1990s on) sits at about 99–100%. Jake's view: a
threshold near the benchmark (he mentioned something like 99.7%), not a loose
one like 90%; the exact numbers are for the team. The WTA
gap is not only 1968–71: the 1970s are at 90%.

## Options considered

- **5a:** (i) integrate directly; (ii) treat separately; (iii) integrate with a
  flag and a sensitivity analysis; (iv) decide after the audit with criteria
  set first (**chosen**).
- **5b, fallback if augmentation leaves gaps** (for team discussion):
  (i) leave missing (understates 1970s players: MNAR); (ii) an Elo-type rating
  from results (available from 1968) in place of rank where lists are
  missing (mixes two instruments: **measurement invariance**); (iii) Elo-type
  rating for everyone as a parallel measure, official rank kept where it
  exists; (iv) contemporary expert year-end lists (A16) as a separately
  labelled variable (expert judgment, not results).
- **5c:** carry the last list forward (the ATP's convention); count only weeks
  with a list; wait for the audit and augmentation (**chosen**).
- **5d:** follow Working Paper §9 (**chosen**).

## Prediction (written before results; never edited afterwards)

Not an experiment. Expected: the audit finds Sackmann's major results for
1968–71 complete (women) or nearly complete (men), and the main 1968–71 gaps
in smaller events and draw sizes.

## Result

Pending the data audit.

## Decision

5a (approach), 5c and 5d accepted by Jake Matarese on 2026-12-18. The 5a
criteria are set before the audit runs. 5b is flagged for team discussion.
Final once a teammate approves the PR.
