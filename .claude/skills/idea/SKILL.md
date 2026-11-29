---
name: idea
description: Take a research idea from a sentence to a tested, documented PR. Logs it in docs/decisions/, branches, implements, runs tests, compares against master and explains the results. Use when someone says "/idea ...", "what if we...", "try ...", or wants to test a change to the method or data.
---

# /idea: from "what if…" to a PR

The person brings the idea and makes the decisions. You do the plumbing and
explain the statistics. Don't ask them to write code or docs unless they say
they want to. Talk in plain words. Tell them each step as you take it, in one
line ("Making a branch so master stays untouched").

## 1. Understand the idea

- Restate the idea in two or three sentences.
- Explain the statistics: what it measures, why it might help the research
  question, what it assumes, known pitfalls, and the name of the concept so it
  can be looked up. Intuition first, formula second.
- Say which brief/working-paper sections it touches (AGENTS.md digest; read
  the full `docs/*.md` for anything you quote).
- If the idea is ambiguous on a **research choice** (a definition, window,
  threshold, population), lay out the options with trade-offs and ask. Don't
  ask about implementation details; decide those yourself.
- If it breaks a guardrail (e.g. tuning a rule so a named player lands
  differently, using Hall status in a Hall-blind model), say so plainly and
  ask before going on.
- Follow AGENTS.md "Protecting the evaluation": holdout players' own results
  stay out of everything you show (their matches still count for their
  opponents, decision 0003), and during the design phase nothing is split by
  Hall status.
- If the idea needs more than one PR (e.g. a refactor plus a method change, or
  a data change), say so and split it.

## 2. Branch

```bash
git status --short          # must be clean; if not, ask what to do with the changes
git switch master && git pull
git switch -c idea/NNNN-short-slug
```

`NNNN` is the next free number in `docs/decisions/` (check open PRs too:
`gh pr list --search "docs/decisions"` and branch names `idea/*`, so two
teammates don't take the same number).

## 3. Record it before testing (pre-registration)

- Copy `docs/decisions/TEMPLATE.md` to `docs/decisions/NNNN-short-slug.md` and
  fill in Idea, Why, Definitions, Options, Brief sections. Status `proposed`.
- **Prediction:** ask the person what they expect to happen and why, and
  record their answer. If they'd rather not guess, write your own prediction
  and label it "(agent's prediction)".
- Show them the entry briefly, then commit it alone:
  `git add docs/decisions/NNNN-*.md && git commit -m "Log idea NNNN: <title>"`.
  This commit's timestamp is the proof the prediction came first.

## 4. Baseline run (before touching code)

```bash
uv run hof run --out results/base
```

The branch still matches master, so this is master's result on this machine.

## 5. Implement

- Change the method in `src/hof/` (notebooks only import from it). Follow
  AGENTS.md "Code".
- Add or update tests for the new logic in `tests/`. If the idea is a
  question rather than a method change, write the analysis as a function in
  `src/hof/` plus a test, and skip to step 7 with its output.
- `uv run hof check --fix`, then `uv run hof check`. Fix failures properly.
  Never weaken or skip a test.
- If the golden test fails because the method changed on purpose:
  `uv run pytest --force-regen`, then check the diff of the regenerated files.

## 6. Compare

```bash
uv run hof run --out results/head
uv run hof diff results/base results/head --csv results/diff.csv
```

## 7. Explain the result

- Summarize the diff in plain words: metric changes (and what each metric
  means), the biggest rank movers, and every stress-test player who moved.
- Compare against the recorded prediction. Surprises are the interesting
  part: offer explanations and say how to check which one is right.
- Be honest about uncertainty: small test sets, noise, multiple comparisons.
  Don't call a change an improvement on one metric alone.
- Never suggest tuning the change so a particular player lands differently.
- Fill in *Result* in the decision entry (leave *Prediction* untouched), set
  Status to `tested`, and commit with the code.

## 8. Ship (ask first)

Ask: "Open a PR for the team to review?" Pushing makes it public. If yes:

```bash
git push -u origin HEAD
gh pr create --title "<short title>" --body-file <body file>
```

Fill the PR template (`.github/pull_request_template.md`): *What changed*
links the decision entry; *What should happen to the rankings* copies the
prediction verbatim from the entry (it was written first). Put the PR link in
the entry's `PR:` line. Tell the person the PR needs one teammate's approval
before it can merge, and that the Report bot will post the official
master-vs-PR comparison on the PR.

If the idea was rejected instead, still offer a PR with only the decision
entry (Status `rejected` and why), so the log keeps the dead ends.
