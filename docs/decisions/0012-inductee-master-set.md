# 0012: The inductee master set: verification, split careers, doubles players

- **Status:** accepted in part. 9a (verification) and 9c (doubles players) decided; 9b (careers split across 1968) flagged for team discussion.
- **Date:** 2026-12-20
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-12-20 (pending teammate PR review)
- **Brief sections:** Brief §8 ("Hall status and induction year stored as validation metadata"), §9, §2 (singles scope); Working Paper §9 (pre-Open careers in a separate historical validation); decisions 0002, 0008 (5a, 5d), 0010; principles P1, P2, P4; issue #9
- **PR:** (link once opened); register rows Q36–Q38 in #16

## What the inductee list is for

The model is built Hall-blind and scores **every** player (0010). The
inductee list is used only afterwards, to compare the model's line with real
inductions. This entry decides how that list is made trustworthy and which
inductees the comparison uses.

## Decisions

**9a. Every row is checked by a person (option i).** Yunzec verifies each
matched row against the Hall's profile: tour, gender, category, the player id
and the evidence. A teammate reviews the result in a PR (a data change, its
own PR). Known fixes: "Bunny Austin" is wrongly matched to a WTA namesake
(Q36); Pancho Segura has two player ids (Q37); five recent rows lack a profile
URL; Gonzalez has no category.

**9b. Careers split across 1968: team discussion.** For some inductees the
data sees only part of the career (it starts in 1968): e.g. Laver's 1969 Grand
Slam but not his 1962 one; Rosewall only from age 33; 11 of Court's 24 majors;
8 of King's 12. A model placing them low would be judging a truncated record
(**measurement error from a truncated observation window**), not making an
error. Options for the comparison:

- (i) compare only careers essentially all in the Open Era (about 53
  inductees; fair test, less precise, loses the 1970s cohort);
- (ii) include split careers, flagged, and report agreement with and without
  them (about 78; a **sensitivity analysis**);
- (iii) move split careers to the historical validation (Working Paper §9)
  with the pre-Open players.

Whatever is chosen: the rule applies to **every** player whose career
straddles 1968, inducted or not (otherwise the comparison is lopsided); the
dividing line ("at least X% of significant seasons or majors from 1968 on",
from an outside source) is fixed before scores are seen; it ties in with the
1968–71 criteria (0008, 5a). Under any option every player is still scored.

**9c. No special treatment for doubles players.** Every inductee is judged on
their singles career as if doubles didn't exist; nobody is labelled a
doubles specialist or filtered out. Jake: "we just evaluate their singles
career as if doubles didn't exist instead of making some distinction". This
avoids a classification step that could be chosen with the outcome in mind.
Consequence: players inducted mainly for doubles (e.g. the Bryans, Woodbridge,
Woodforde) will likely sit below the line and appear in the disagreement list
(0010), where the reason is visible; it lowers the headline agreement rate.

## Evidence (names and counts only, 0002)

Source list: 213 players (113 Master Player, 100 Recent Player), plus 51
contributors and 6 wheelchair players not used. 94 matched (87 exact, 7 by
reviewed alias; 56 ATP, 38 WTA), 121 unmatched, all pre-Open careers.
Matched, by birth year as a rough guide: 53 born 1947 or later; 25 born by 1946
with 60+ Open Era matches (split careers); 15 born by 1946 with 1–57 matches
(really pre-Open careers); 1 wrong match. The 94 in 0010 therefore overstates
the comparison set.

## Options considered

- **9a:** (i) one checker plus PR review (**chosen**); (ii) two independent
  checkers (**inter-rater reliability**).
- **9b:** see above (team discussion).
- **9c:** leave doubles specialists out of the comparison; label them as a
  separate group; treat them like everyone else on their singles record
  (**chosen**).

## Prediction (written before results; never edited afterwards)

Not an experiment.

## Result

Not applicable until a method exists.

## Decision

9a and 9c accepted by Jake Matarese on 2026-12-20; 9b flagged for team
discussion. Final once a teammate approves the PR.
