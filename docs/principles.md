# Working principles

General rules the team has adopted that cut across individual decisions. Each
one names where it comes from and which decisions apply it. They feed the
design memo (Brief §12.1). Change one only through a `docs/decisions/` entry.

## P1. Measure, don't assign

When something's value or strength matters (a tournament, an era, an
opponent), estimate it from the data, e.g. who actually played and how
strong they were at the time. Don't give it a value by label ("Masters",
"Grand Slam", "1970s"). Labels are kept as provenance and context, never as
the measurement.

- **Source:** Brief §6 "Tournament value over time" ("Can field quality or
  participation be measured rather than assigned subjectively?") and "Era and
  opponent strength" (an empirical question, no preset era bonus).
- **Adopted:** Jake Matarese, 2026-11-29.
- **Applied in:** 0004 (event value from field strength, not `tourney_level`).

## P2. Keep every observation; weight it by its context

No match is dropped because of its label. It stays in the data with its
context recorded, and the method decides how much it counts, for a stated
reason. The two kinds of reason are kept apart: **opponent strength** (handled
by measurement, P1) and **stakes/effort** (dead rubbers, exhibitions), which
need their own rule. Events below the highest international level (juniors,
seniors, ITF circuits, consolation plates) are kept but count zero.

- **Source:** Brief §8 (keep raw data and provenance; derive scores later),
  Working Paper §1 ("the highest international level").
- **Adopted:** Jake Matarese, 2026-11-29.
- **Applied in:** 0004.

## P3. Document everything

Every data problem, augmentation idea and open question is written down when
it's found: a row in [`data-register.md`](data-register.md) or a
`docs/decisions/` entry. Rows are never deleted.

- **Source:** Brief §8 (provenance, quality flag per variable), §11.
- **Adopted:** Jake Matarese, 2026-11-29.

## P4. A gap in our source is not a gap in history

When data is missing, first ask *why*. It may never have existed (no ATP
rankings before August 1973), exist but be missing from Sackmann (WTA rankings
1975–83), or exist but be unreliable. Only the first is a true limit on
what we can measure. The second is an augmentation task, and the third a
quality flag. Each register row says which.

- **Source:** Brief §2 (data-availability breakpoint, decided after a data
  audit), §8 ("Third-party sources must be documented and independently
  validated").
- **Adopted:** Jake Matarese, 2026-11-29.
- **Applied in:** `data-register.md` ("Gap type").
