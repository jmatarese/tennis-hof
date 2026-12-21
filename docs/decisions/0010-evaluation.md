# 0010: Evaluation: Hall status is used only after the fact

- **Status:** accepted (7c tentative: the disagreement list is the agreement measure for now)
- **Date:** 2026-12-18
- **Proposed by:** Jake Matarese
- **Decided by:** Jake Matarese, 2026-12-18 (pending teammate PR review)
- **Brief sections:** Brief §6 "Threshold discovery" and "Robustness", §10 (methods), §11 ("Do not require the model to reproduce every historical induction or omission"; report disagreement), §12.3 (one method without Hall status), §16; Working Paper §2 (Hall status as "an external validation benchmark rather than the answer the model is trained to reproduce"), §7; decisions 0001, 0002, 0009; issue #7
- **PR:** (link once opened)

## Idea

Hall status is a human decision, not ground truth (**label noise / label
bias**: votes reflect achievement but also reputation, era, nationality and
ballot timing). So:

- **7a. Every model is built Hall-blind.** Hall status is used only after the
  fact: (1) to compare the model's output with real inductions, and (2) to
  study which kinds of players got in or didn't, to see which traits voters
  seem to over- or under-emphasise. (2) may use a supervised tool (e.g. a
  logistic regression of "inducted?" on career traits), but it **describes
  the voters**; it never scores players or feeds back into the model.
- **7b. The Hall-caliber line is not fitted to the votes.** It comes from:
  - **(ii) a boundary discovered in the data** without labels (mixture
    models, change-point detection, clustering). "No stable boundary" is a
    valid result (Brief §16);
  - **(iv) a stability band** on top: for each player, the share of reasonable
    specifications (peak windows, weights, era adjustments) under which they
    clear the boundary. **Missing-data assumptions are one of these
    specifications** (added 2026-12-21, Jake): "we conduct similar
    sensitivity analyses to determine whether a player's eligibility
    classification remains stable under different plausible missing-data
    assumptions." Whatever is still missing after augmentation and the audit
    (0007, 0008) is filled by each plausible fallback in turn (e.g. leave
    missing, Elo-type rating, expert year-end lists), and the report says
    whose verdict depends on the choice (**sensitivity analysis for missing
    data**; a **tipping-point analysis** asks how far the missing values would
    have to lean to flip a verdict). Single-rule checks already planned (0005
    walkovers, 0006 unknown endings, 0009 comeback tails) are special cases;
  - **(i) the Hall's automatic-ballot rule** (5 majors, or 3 majors and 13
    weeks at No. 1; `ithf_rule` in `src/hof/model.py`) kept as a simple
    baseline to compare against.
- **7c. Agreement with the Hall is reported as a disagreement list** (for
  now): every inductee below the line and every non-inductee above it, with
  their stability share. Reported, never tuned away (§11).
- **7d. Test design:**
  - the locked 20% holdout (0001) is the final check: the finished method is
    run once on it, and agreement on held-out players is compared with
    agreement on the players we saw while designing;
  - plus a **time comparison**, as part of the voter analysis: agreement with
    each era's induction classes, to see whether voting standards changed. A
    finding about voters, not a test of the model;
  - players whose verdict isn't in yet (recently eligible, not yet inducted)
    are labelled **verdict pending**: shown in the output and in their own
    section of the disagreement list, **never counted as "not inducted"**.
    Jake: "you can't count them as no."

## Why (the statistical reasoning)

**Why not fit the line to the votes.** The placeholder's `fit_threshold`
tries every cutoff and keeps the one that best matches real inductions (F1 on
players eligible up to 2010). Even with a Hall-blind score, the yes/no answer
is then learned from the votes: a supervised model in disguise, which can't be
tested fairly against the same Hall.

**Why agreement still means something.** If a model built without Hall status
still places inductees above the line, that's evidence it measures what voters
recognise (**convergent validity**). Disagreements are not automatically model
errors; they may show what voters over- or under-weight.

**Why the holdout still matters for Hall-blind models.** Nothing is fitted to
votes, but our own design choices were made while looking at visible players
(the stress tests among them). Agreement that drops on held-out players would
show those choices were fitted to the players we saw (**overfitting through
researcher degrees of freedom**).

**Why "verdict pending".** A recently eligible player who isn't inducted
hasn't been rejected; voters may not have reached them yet (many inductees
weren't elected in their first eligible year). Counting them as "no" would
manufacture false disagreements. That's **right-censoring** (0009).

## Evidence (counts only, 0002)

Preliminary inductee list (#9): 94 matched (56 ATP, 38 WTA). 15 are in the
holdout (6 ATP, 9 WTA), 10 are stress tests, 69 others are visible for design.
17 were inducted in 2016 or later. Base rate about 94 of ~12,400 players with a
tour-level match, so plain accuracy is meaningless (**class imbalance**). With
15 held-out inductees, one player flipping moves the inductee hit rate by
about 7 points: final numbers need confidence intervals.

## Options considered

- **7a:** supervised benchmark as a model (not chosen); Hall-blind models,
  Hall status after the fact including a descriptive voter analysis
  (**chosen**).
- **7b:** fixed rule set in advance (kept only as the baseline (i)); fitted to
  votes (rejected); probability of induction (rejected: needs fitting to
  votes); discovered boundary + stability band + baseline (**chosen**).
- **7c:** threshold-free measures (e.g. AUC), precision/recall, disagreement
  list (**chosen for now**; others can be added before results are seen).
- **7d split:** holdout only; holdout plus time comparison (**chosen**).
- **7d pending verdicts:** leave out; label "verdict pending" (**chosen**);
  count as "no" (rejected: biased).

## To set before results (pre-registration)

- How long after eligibility a player stops being "verdict pending" (e.g. N
  ballots), fixed with the career-end definition (0009).
- How the eras are grouped for the time comparison.
- Any added agreement measure (7c).

## Prediction (written before results; never edited afterwards)

Not an experiment.

## Result

Not applicable until a method exists.

## Decision

Accepted by Jake Matarese on 2026-12-18; 7c tentative. Final once a teammate
approves the PR.
