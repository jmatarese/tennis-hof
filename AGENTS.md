# Notes for coding agents

This repo ranks ATP players for the International Tennis Hall of Fame, using
Jeff Sackmann's ATP data and the Hall's real inductions to test the method. The
people working in it are mathematics students who are new to Git and Python
tooling. Explain what you do in plain words, and teach the workflow rather
than hide it.

The method and the data choices (which statistics count, weights, eligibility,
which tournaments or years, how to evaluate) are the team's research. Lay out
options and trade-offs; never decide them.

**Explain the statistics.** Whenever you propose, implement or report on an
analysis, say what the technique measures, why it fits (or doesn't fit) the
question, what it assumes, and what it cannot tell us. Name the concept (e.g.
multicollinearity, shrinkage, survivorship bias) so it can be looked up. Show
the intuition before the formula. The team wants to learn the reasoning, not
just get the numbers.

The project brief and working paper in `docs/` set the scope and guardrails.
They are guidance, not rules; when a choice touches them, say which section
applies and let the team decide. The digest below covers the key points. Read
the full `.md` text before quoting it or settling a scope or method question.

## Guiding documents: digest

Brief v0.2 (Oct 2026, `\citep{brief}`) and Working Paper v0.1 (Sep 2026,
`\citep{workingpaper}`), both in `docs/`.

**Question:** can a transparent, statistically defensible framework decide
whether a player's *actual* competitive achievements meet a Hall-caliber
standard? Not a GOAT ranking, not pure peak, not injury counterfactuals, not
reproducing past votes. Independent UChicago student/faculty work, not ITHF
endorsed. "No stable threshold exists" is a valid result.

**Scope:** singles (doubles only as context for singles players; doubles
specialists out). Open Era from 1968. ATP data starts 1972 and WTA 1973; how
1968–71 is treated is decided after a data audit. Men and women in one
framework, possibly calibrated separately. Pre-Open careers (e.g. Connolly) go
in a separate historical validation, missing vars stay missing. Calibration
population: broad, about 100–150 Open Era players per gender (inductees, major
champions, No. 1s, long-time Top 10, non-inducted contenders, clearly sub-Hall
controls), not only borderline cases.

**Hall status = validation metadata:** hidden from blind or unsupervised model
building. At least one approach must not use it. Supervised models are only a
benchmark, because past votes are human decisions, not ground truth.

**Six-dimension hypothesis** (weights illustrative, unvalidated, to be tested;
even a 100-point index may be wrong): Career perf 25 (W%, era/strength-adjusted
W%) · Majors 25 (titles, F/SF/QF depth, major W%, field strength) · Ranking 20
(peak, weeks #1, Top-5/10 duration, year-end) · Tournaments 15 (titles, title
rate, Masters/equivalents) · Elite opponents 10 (vs Top-10/5/#1, schedule
strength) · Peak 5 (best 1/3/5-yr windows, peak Elo).

**Research problems:** construct validity (index vs band/probability/stability)
· double counting (test correlation, multicollinearity, ablation) · peak vs
longevity (test 1/3/5-yr windows) · era/opponent strength as an empirical
question, no preset era bonus · tournament value over time (early AO/RG fields,
Tour Finals/Masters status: measure field quality, don't assign it) · ranking
depends on contemporaries · H2H distorted when primes don't overlap (try
rating-at-match/prime overlap vs raw) · discover thresholds, don't pick a
cutoff first · robustness: how often a player qualifies across specs.

**Injury:** measure accomplishments, not counterfactuals. No injury bonus, but
don't penalize short careers twice. Test whether peak/quality data alone
recognize them.

**Data:** keep raw data and provenance first, derive scores later. Player,
season and match level where possible. Per variable or source: URL,
extraction date, definition, quality flag. Explicit missingness over invented
proxies. Never silently map modern tournament categories onto historically
different events (explicit comparability rule for Masters predecessors).
Third-party sources must be documented and independently validated.

**Guardrails:** write down hypotheses, definitions and stress tests before
seeing results (see `docs/decisions/`). Never change a rule because one player
lands "wrong" (only for a general reason). Don't have to reproduce every
induction. No mandatory major-title requirement. Absolute/capped scoring so new
GOAT records don't move the bar. Report disagreement and uncertainty. Keep out
character, sportsmanship, cultural impact.

**Stress tests** (fixed in advance, not desired outcomes): del Potro (injury-
limited quality) · Roddick/Stich (consistency vs major depth) ·
Gerulaitis/Gottfried (reputation vs stats) · Austin/Connolly (peak without
injury credit) · McEnroe, esp. 1984 (GOAT peak, fewer majors) · Muster
(concentrated, surface-heavy dominance) · Ferrer (no major) · Safin (majors vs
consistency) · Hewitt/Roddick/del Potro (ranking timing) ·
Sampras/Agassi, Evert/Navratilova (adjusted H2H).

**Methods (options):** capped/diminishing-returns index · Hall-blind clustering
and dimension reduction · supervised benchmark · Elo · ablation · bootstrap
and sensitivity · change-point/mixture threshold tests · holdout validation ·
separate men/women calibration.

**Deliverables:** pre-modeling design memo → dataset and data dictionary →
2+ materially different models (one Hall-blind) → robustness analysis →
technical paper → nontechnical summary → Hall-facing framework or band only if
the evidence supports it (informs voters, never decides).

**Phase order:** research design → data audit on a small diverse sample →
pre-registration memo → full dataset and EDA → only then models.

## Protecting the evaluation (team decisions, always apply)

- **Holdout** (`docs/decisions/0001-holdout-set.md`): about 20% of players are
  locked away until the final evaluation. Drop them from every analysis, table
  and plot with `df[~holdout.mark(df)]` (`src/hof/holdout.py`; for matches,
  check both `winner_id` and `loser_id`). Never show their results. Never
  change the salt or fraction.
- **Blind design phase** (`docs/decisions/0002-blind-design-phase.md`): until
  the pre-registration memo is merged, never show a performance statistic
  split, sorted or coloured by Hall status, and never check how a candidate
  definition affects inductees as a group. Counts are fine, and so are the 16
  stress-test players (`data/stress_tests.csv`).

## Commands

- `uv run hof check` runs lint, format and tests. Run it before every push; it is what CI runs.
- `uv run hof check --fix` fixes lint and formatting.
- `uv run hof run --out results/x` runs the method.
- `uv run hof diff results/a results/b` compares two runs.
- `uv run hof doctor` diagnoses the environment. Run it first when something fails to run.

Always use `uv run`. Never `pip install`; add dependencies with `uv add <pkg>`
(or `uv add --dev <pkg>`), which updates `pyproject.toml` and `uv.lock`.

## Workflow

- To take an idea from "what if…" to a PR, follow `.claude/skills/idea/SKILL.md`
  (in Claude Code: `/idea <the idea>`). Other agents: read that file and follow
  the same steps.
- Every idea, decision and experiment gets an entry in `docs/decisions/`,
  committed *before* its results are run. Rejected ideas stay in the log too.
- Every data problem or augmentation idea you notice gets a row in
  `docs/data-register.md` in the same step, before you report it. Nothing found
  goes unrecorded. Team principles that cut across decisions are in
  `docs/principles.md`.
- The default branch is `master`. Never commit to it. Branch, push, `gh pr create`.
  Fill in the PR template, including the prediction of what the rankings will do.
- One idea per PR. A refactor and a method change are two PRs, so the report
  comment shows the effect of each. A data change (snapshot or inductee list) is
  its own PR too.
- If the golden test fails because the method changed on purpose, regenerate it
  with `uv run pytest --force-regen` and commit the new files. If you did not
  mean to change the method, the failure is a bug: fix the code.
- Never skip, weaken or delete a test to make CI pass. Stop and explain instead.

## Code

- The method lives in `src/hof/`. Notebooks only import from it.
- Only `data.py` knows where the data lives. Validation there rejects malformed
  data; it never filters. Filtering is a method decision and lives in the pipeline.
- Every number in the paper comes from `paper.py`; never hard-code results in `.tex`.
- The team uses macOS and Windows (WSL): use `pathlib`, pass `encoding="utf-8"` to every
  `open`/`read_text`/`write_text`, and write CSVs with `lineterminator="\n"`.
- Keep it plain: pandas, functions, a dataclass when needed. No frameworks.
- Personal, uncommitted agent instructions go in `CLAUDE.local.md` (gitignored).
