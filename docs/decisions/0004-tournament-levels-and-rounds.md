# 0004: Tournament levels and rounds: keep every match, with context; measure event value

- **Status:** accepted (weighting method and field-strength formula deferred to #10)
- **Date:** 2026-11-29
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-11-29 (pending teammate PR review)
- **Brief sections:** Brief §6 "Tournament value over time", §8 (explicit comparability rule for Masters predecessors; quality flag per variable), §11 ("Do not silently substitute modern tournament categories for historically different events"); issue #1
- **PR:** (link once opened)

## Idea

Don't decide by tournament code which matches "count". Keep every singles
match in the data, record its context (event type, format, stakes, field
strength), and let the method weight matches by that context. An event's value
is **measured** from who actually played (field strength at the time), not
assigned from Sackmann's `tourney_level` codes. Dead rubbers get zero weight.
Sackmann's data is the starting point, and we will reorganise and augment it.

## Why (the statistical reasoning)

**Sackmann's codes are not measurement-invariant.** A measure is *invariant* if
it means the same thing in every era. These codes are applied after the fact,
and inconsistently (snapshot v1, non-holdout players):

- ATP `M` goes back to 1968 (Cincinnati, Rome, Canada...) though the
  Masters 1000 series began in 1990. The year-end Masters is coded `M` for
  1970–89 and `F` from 1990.
- WTA year-end championships are coded `F` only in 1975, 2000–14 and 2016+,
  and `W` (an ordinary event) in 1976–99 and 2015.
- WTA tiers `T2`–`T4` exist only for 2000–08. The 1990s are mostly `W`.
- ATP Olympics are `A` for 1984–2021 and `O` only in 2024. The Next Gen Finals
  (under 21) are coded `F` like the Tour Finals.

**Field strength varies within a code.** Mean number of top-10 players per
event (lower bound: non-holdout players only): ATP majors 6.5 in 1973–89 vs
7.2 since; the 1974 and 1984 Australian Opens had 2 and 3, the US Open 7–8.
Measuring the field captures this. A code can't.

**Two different reasons a match can be "worth less", which need different
tools:**

1. **Opponent strength.** A win over weak opposition (a zonal Davis Cup tie
   averages 0.2 top-10 players) says little. Opponent-adjusted measures (Elo,
   field strength) discount it automatically, with no hand-set weight.
2. **Stakes and effort.** A dead rubber, an exhibition, or a round-robin match
   that can't change who advances changes how players play (rest, injury
   risk). The result measures something other than competitive ability:
   **measurement error** that depends on context. Opponent adjustment doesn't
   fix this, so it needs its own rule.

Team events also involve **selection** (federations pick players, and players
choose whether to play) and conditions outside a player's control (home
captain picks the surface). Only singles rubbers are in our data; doubles is
out of scope (Brief §1).

**How to formalize "worth less" (to be settled in the Elo/method design,
#10):** candidate approaches, not yet chosen:

- (a) Opponent strength only, via Elo or field strength. Context weights all 1,
  except dead rubbers at 0.
- (b) **Predictive validity:** estimate each context's weight (or Elo K-factor)
  as the value that best predicts *future competitive* matches out of sample.
  If exhibition results predict later tour results poorly, the data give them
  a low weight. Hall-blind and data-driven, but the choice of "competitive
  target" matches is itself a decision.
- (c) Fixed weights written down in advance (e.g. team event 0.5), as a
  sensitivity analysis.

## Definitions

- **Match universe:** every singles match row in the loaded files, at every
  level and round. No row is dropped because of its level code or round.
- **Context fields** added per match (in a derived table, raw data untouched):
  - `event_type`: ours, not Sackmann's (tour event, major, year-end
    championship, Olympics, team event, exhibition, junior, senior, ITF
    circuit, consolation), assigned by event name and year from a documented
    table with a source per row;
  - `format`: knockout / round robin; `best_of`; scoring system
    (standard / pro set / VASSS 31-point / one set);
  - `dead_rubber`: True / False / unknown (team events);
  - `field_strength`: measured from the entrants' rank (and later Elo) at the
    time of the event; exact formula to be decided with #10.
- **Dead rubbers:** weight 0 in every performance measure, kept in the data
  with the flag. A rubber is dead if the tie was already decided before it
  started. Our data has only singles rubbers (with `match_num` as rubber order),
  so ties whose doubles result matters need tie-level data from an outside
  source (Davis Cup / BJK Cup records). Until then `dead_rubber = unknown`.
- **Event value:** measured field strength (option C on issue #1), not
  `tourney_level`. Sackmann's codes are kept as raw provenance only. Any
  official historical category (e.g. "Grand Prix Super Series") can be
  augmented as metadata from documented sources, never as a silent mapping.

## Options considered

- **A. Use Sackmann codes as given:** simplest, but imports the inconsistencies
  above (violates Brief §11 unless every case is documented).
- **B. Hand-written comparability table** of official categories: transparent
  but assigned, not measured.
- **C. Measured field strength (chosen):** follows Brief §6. Depends on
  rankings (ATP from 1973, WTA from 1984 in v1) or an Elo we build, so pre-ranking
  years need Elo or augmented rankings (issue #5).
- **Hard inclusion lists** (drop Davis Cup, Olympics, round robins, exhibitions):
  rejected as the main rule. Dropping throws away information, and the reason a
  match is "worth less" is better captured by weights tied to a stated cause.
  Each drop rule can still be run as a sensitivity check.

## Still to settle (marked to revisit)

- Exact weighting approach (a/b/c above): with the Elo design, #10.
- Field-strength formula: with #10 and the data audit.
- **Non-tour rows: decided.** WTA `CC` ITF circuits (1,223 matches), `J`
  juniors (4), `35+H`/`50+H` seniors (145) and consolation plates (~577) stay
  in the data with their `event_type`, at **weight 0** in every performance
  measure, for both tours.
- **Exhibitions (`E`, 234 matches): decided per event.** Sackmann's `E` is a
  label, not a measurement (P1). Each event gets classified in the event table
  (A1): if it was a real event at the highest international level that just
  had a weak field (e.g. possibly Tokyo Gunze, 1974–87, 2.4 top-10 players on
  average), it is weighted like any other match and its field strength does
  the discounting. If it had no competitive stakes (a true exhibition), it is
  treated under the stakes rule, like dead rubbers. Reason: the
  research question is achievement "at the highest international level"
  (Working Paper §1), and the tournament dimension is "tour-level" (Working
  Paper §3; Brief §2 "tour-level results"). This also keeps the tours
  symmetric, since ATP Challenger/ITF matches aren't loaded. Register row Q18.
- **One-set and odd-format matches** (16 ATP, 75 WTA): kept with `format`.
  These are 1968–79 pro sets (`10-7`), VASSS 31-point scoring (`31-24`) and
  single sets. A few are corrupted: `3-Oct` is `10-3` mangled into a date by a
  spreadsheet, and `6-36-3` is probably `6-3 6-3`. Goes to the data audit
  (issue #3).

## Augmentation this implies (for the data audit, then the full dataset)

- An event table: event × year → our `event_type`, official category from
  historical sources (with URL and date), draw size, field strength.
- Davis Cup / BJK Cup tie results, to identify dead rubbers.
- Fixes for corrupted scores, with a documented source.

## Prediction (written before results; never edited afterwards)

Not an experiment. Expected: the context fields change no rankings by
themselves. Effects appear once weights are chosen (#10). Among stress-test
players, zero-weight dead rubbers and context weights move career win % by
about ±0.01 (Davis Cup W% differs most for Muster .857, Evert .947,
Navratilova 1.000 and Gottfried .364). Measured event value moves *achievement
counts* more than win %, especially for players whose "Masters" titles came
before 1990 (McEnroe 5, Gerulaitis 3 under Sackmann codes) and for Evert,
Navratilova and Austin, whose year-end titles are coded as ordinary events.

## Result

Not applicable until #10.

## Decision

Accepted by Jake Matarese on 2026-11-29: keep every match with its context;
dead rubbers, juniors, seniors, ITF circuits and plates weight 0; exhibitions
classified per event; event value measured (option C), not taken from
`tourney_level`. The weighting method (predictive validity, precision
weighting or fixed weights) is left for a team discussion with #10. Final
once a teammate approves the PR.
