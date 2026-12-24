# Ideas and notes to self

A parking lot for thoughts that aren't decisions yet: things to remember,
raise with the team, or try later. Anyone can add one. When an idea is acted
on, link where it went (a decision, an issue, a PR) and leave the note here.

Newest first. Format: date, who, the note, where it went (if anywhere).

- **2026-12-24, Jake:** "Maybe we do regression imputation for any missing
  data and include that in the sensitivity score/analysis." Would be one of
  the plausible missing-data assumptions in the 0010 sensitivity analysis.
  To check: plain regression imputation makes results look more certain than
  they are (stochastic regression or **multiple imputation** fixes that); it
  assumes data are missing at random given the predictors (MAR); predictors
  must never include Hall status (0002). → not yet placed.

- **2026-12-21, Jake:** "We conduct similar sensitivity analyses to determine
  whether a player's eligibility classification remains stable under different
  plausible missing-data assumptions." → recorded in
  [0010](decisions/0010-evaluation.md) (part of the stability band).
- **2026-12-20, Jake:** A single score per player is too simple; consider a
  profile, a band or a probability instead (Brief §6 construct validity,
  §16). → for #10, on the team discussion list.
