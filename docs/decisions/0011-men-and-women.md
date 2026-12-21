# 0011: Men and women: one framework, rated within each tour

- **Status:** accepted
- **Date:** 2026-12-20
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-12-20 (pending teammate PR review)
- **Brief sections:** Brief §10 ("alternative men/women calibration under one conceptual framework if data-generating processes differ historically"), §6 "Era and opponent strength", §9 (evaluate all eligible players under the same construct); Working Paper §6 ("Can men and women use the same conceptual framework while allowing different calibration where historically necessary?"); decisions 0004, 0007, 0010; issue #8
- **PR:** (link once opened)

## Idea

**One process, applied separately to each tour.** The same dimensions, the
same metric definitions, the same normalisation steps and the same weights are
used for men and women. Each player is measured against their own tour: women
among women, men among men. The Hall-caliber line (0010: discovered boundary +
stability band) is found **separately** in each tour's data. Jake: "the way we
rate them amongst themselves is the same".

- **8a: separate calibration (option iii).** Two tours are never pooled into
  one distribution, and the two lines may sit at different normalised levels.
- **8b: same dimensions, definitions and weights for both tours.** A measure
  differs between tours only where it doesn't exist for one of them (e.g.
  missing ranking lists, 0008), and that is handled by the missing-data rules
  (0007), not by a tour-specific weight. Best-of-5 majors get no credit of
  their own. Jake: a men's major is not worth more *because* it is best of 5,
  but because it is the major (e.g. Wimbledon). Event value comes from field
  strength (0004), which already captures that.

## Why (the statistical reasoning)

**Measurement invariance.** A .700 career win % doesn't mean the same thing on
both tours: women's win % is more spread out (SD .106 vs .098) with a higher
top (.911 vs .832). On a pooled raw scale the top 5% holds 25 women and 18 men
although women are 44% of established players. Normalising within each tour
compares like with like.

**Era effects differ by tour.** Dominance came in different decades: the top 3
won 82% of women's majors in the 1980s but 51% of men's; 82% of men's in the
2010s but 42% of women's. Any era or field-strength adjustment is therefore
computed within a tour (fits 0004 and 0007, which already normalise within
the tour's own week, event and field).

**Why find the line per tour (iii) rather than one line on the normalised
scale (ii).** (ii) assumes "top x% of your tour" means the same achievement on
both tours; (iii) doesn't assume it. The cost of (iii) is less data per line
(about 375 established women vs 485 men), so the women's boundary will be less
stable (**variance vs bias trade-off**); the stability band (0010) reports
that.

**Same weights.** Allowing tour-specific weights adds choices that could drift
toward whatever looks right (**researcher degrees of freedom**); nothing in the
data so far shows the dimensions matter differently by tour.

## Evidence (snapshot v1, non-holdout, tour-level, no Davis Cup; no Hall split)

| | ATP | WTA |
|---|---|---|
| Better-ranked player wins, non-majors | 64.7% | 65.6% |
| Better-ranked player wins, majors | 70.4% | 71.1% |
| Players with 200+ matches | 485 | 374 |
| Career win % median / 99th pct / max | .506 / .817 / .832 | .516 / .838 / .911 |

Top-3 share of majors by decade: ATP .44 / .51 / .52 / .60 / .82 (1970s–2010s);
WTA .59 / .82 / .70 / .60 / .42.

The majors bump in favourites winning is about the same with best-of-5 (men)
and best-of-3 (women), so it seems to come from draw structure rather than
format (analysis D9). Stress tests, career win % as z-score within own tour:
McEnroe 3.0, Evert 3.4, Navratilova 3.1, Sampras 2.6, Austin 2.5.

## Options considered

- **8a:** (i) one pooled line on raw measures (rejected: assumes measurement
  invariance the data contradicts); (ii) normalise within tour, one line on the
  common scale; (iii) same process, line found separately per tour
  (**chosen**); (iv) find lines separately, pool if they agree (pre-registered
  pooling test).
- **8b:** same weights (**chosen**); tour-specific weights.

## Reported, not used to change the method

The two tours' lines are compared on the normalised scale and the comparison
is reported (does a Hall-caliber woman sit as far above her tour as a
Hall-caliber man?). It describes the tours; it does not trigger pooling.

## Prediction (written before results; never edited afterwards)

Not an experiment. Expected: the women's line is less stable than the men's
(fewer players); the two lines sit at similar normalised levels.

## Result

Not applicable until a method exists.

## Decision

Accepted by Jake Matarese on 2026-12-20. Final once a teammate approves the PR.
