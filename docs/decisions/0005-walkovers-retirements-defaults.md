# 0005: Walkovers, retirements, defaults and unfinished matches

- **Status:** accepted (walkover rule tentative)
- **Date:** 2026-11-30
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-11-30 (pending teammate PR review)
- **Brief sections:** Brief §7 "Injury" (measure accomplishments, not counterfactuals; don't penalize short careers twice), §11 (keep character and sportsmanship out), §6 "Robustness"; issue #2
- **PR:** (link once opened)

## Idea

Every match that didn't end normally stays in the data with its flag. Each one
feeds two things separately:

- **Advancement** (the achievement record: rounds reached, titles). A round
  won by walkover, retirement, default or an unfinished match **counts**.
- **Performance** (win %, Elo, records against top players). Retirements
  and defaults count as a loss for the player who stopped and a win for the
  opponent. Walkovers and unfinished matches count for **nothing**.

## Why (the statistical reasoning)

**Walkovers: no ball was struck.** A walkover says who was available (health,
scheduling), not who plays better. Counting it in win % or Elo would add error
unrelated to skill (a **measurement validity** problem). As far as we know,
the tours' official win–loss records also leave walkovers out; the audit
confirms. The player still advanced, so advancement counts.

**Retirements: the result stands.** In snapshot v1 the retiring player was
behind in games in 85% of retirements (ATP 3,409 of 4,008; WTA 2,525 of 2,946).
That's **informative censoring**: when the match stops depends on how it was
going. So:

- **Dropping retirements** would mostly remove matches the retiree was losing
  and inflate their win % (*selection bias*). Rejected.
- **Partial credit** (each player gets their win probability from the score at
  retirement) estimates who *would have* won: a **counterfactual**, which Brief
  §7 rules out. Rejected.
- **Telling injury from quitting** isn't possible from the data (no reason
  column, and injury itself causes falling behind). With every retirement
  counted as a loss, the distinction doesn't change the rule.
- Counting the loss keeps every match **zero-sum** (one win, one loss), so Elo
  needs no special handling. An asymmetric rule (a win for one, nothing for the
  other) would inject rating points, i.e. *rating inflation*.

**Brief §7 "don't penalize twice":** counting injury retirements as losses
costs injury-hit players a little win %. Stress tests: del Potro .713 with
them, .728 on completed matches only. The other stress-test players move
between 0.1 and 1 point. This is reported through the sensitivity check below,
not hidden.

**Defaults: a result under the rules of the sport.** A disqualification (e.g.
for racquet abuse) is applied under the rules of competition, like a point
penalty: the player lost the match on court. Brief §11 keeps *off-court*
character, sportsmanship and contribution out of the model. A default is a
competitive result, so it counts as a loss.

**Unfinished matches** (`Played and unfinished`, `ABD`): no completed result,
so no performance credit for either player. Advancement counts.

## Definitions

Classify each match by its score string (first match wins):

| Class | Score contains | Performance | Advancement |
|---|---|---|---|
| walkover | `W/O`, `Walkover`; or `DEF`/`Def.` with no game score (no `d-d` before it) | nothing (both players) | counts |
| default | `DEF`, `Def.` after at least one game score | win / loss | counts |
| retirement | `RET`, `Ret.` | win / loss | counts |
| unfinished | `ABD`, `ABN`, `unfinished` | nothing (both players) | counts |
| unknown | empty, `UNK`, `NA`, `&nbsp;` | win / loss, flagged `ending unknown` (0006) | counts (0006) |
| completed | anything else | win / loss | counts |

Counts in v1 (all players): walkover 1,307 ATP / 1,265 WTA; retirement 4,012 /
2,948; default 161 / 28; unfinished 31 / 7; unknown 105 / 179.

**Sensitivity check (planned, Brief §6):** every flag stays on the match, so
each performance measure is also computed (1) on completed matches only and
(2) with walkovers counted as win/loss. We report how far each player moves.

## Options considered

- **Walkovers:** (a) count as win/loss; (b) nothing in performance, advancement
  counts (**chosen, tentative**: Jake prefers it but wants to revisit once the
  audit confirms the tours' own convention).
- **Retirements:** loss for the retiree (**chosen**); nothing for the retiree
  if injured (rejected: the cause isn't observable, and it breaks zero-sum
  Elo); leave out (rejected: selection bias); partial credit (rejected:
  counterfactual, Brief §7).
- **Defaults:** count mid-match defaults (**chosen**), including conduct; no-show
  defaults follow the walkover rule (**chosen**); leave all out (rejected).
- **"Only positive performance counts"** (losses never subtract; an
  accumulation-only method): considered and **rejected**. It can't tell a
  700–300 career from a 700–50 one, it rewards volume (peak vs longevity,
  Brief §6), and it conflicts with the working paper's win-% dimensions.

**No-show defaults are walkovers.** A match is classed by what happened, not
by what the source calls it (principle P1). A `DEF` with no games played means
no ball was struck, so it follows the walkover rule. In the ATP 1970s–80s that
is 106 of 129 defaults (register Q25). Jake: "if they are walkovers in all but
name then they should go as walkovers."

## Still to settle

- **Era rates** (register Q26): retirements per 1,000 matches rise from ~10
  (early 1970s) to ~30 (2010s). Whether early retirements went unrecorded is a
  data-audit question (P4).

## Logged for later (#10)

- **Advancement weighted by the strength of the path:** reaching a quarterfinal
  by beating top players should probably be worth more than reaching it through
  walkovers or a weak draw. Jake: "QF would be worth more by the fact that
  competition is heavier." To be designed with field strength (0004, P1).

## Prediction (written before results; never edited afterwards)

Not an experiment. Expected: under these rules, stress-test players' career
win % differs from "count everything" by at most about 0.5 points (walkovers
are a small share), and from "completed matches only" by at most about 1.5
points (del Potro, through retirements).

## Result

Not applicable until features are built.

## Decision

Accepted by Jake Matarese on 2026-11-30; walkover rule tentative (revisit
after the audit). Final once a teammate approves the PR.
