# eval-task-review

A skill for reviewing coding evaluation tasks - benchmark problems, RL environments, take-homes, interview exercises - for the defects that make them measure nothing. I author and review these tasks professionally; this is the checklist I use, with the checks split into files so you can add your own.

## Why tasks fail

Most broken evaluation tasks are not obviously broken. They run, the reference solution passes, and a capable solver still gets through without having the skill - usually because something in the environment lets it check its own answer.

## Install

Copy `eval-task-review/` into your skills directory, restart your tool, then:

```
/eval-task-review
```

Point it at a task - a repo, a brief, a verifier - and it will work through the checks in `checks/`.

## Extending it

The checks are one file each in `checks/`. To add your own, copy the shape in `checks/README.md`. The skill reads every `.md` in that folder.

For rules you cannot publish - client-specific scoring, contract-specific requirements - create `checks.local/`. It is gitignored, and the skill reads it the same way.

## The AI-authorship check

`scripts/ai_tells.py` flags passages carrying common machine-writing signals across three layers: typography, register vocabulary, and structure.

It emits **no score and no verdict**, on purpose. None of these signals is reliable alone, and a number gets treated as truth however it is captioned. It tells you which signals fired and on which lines, lists the legitimate causes that produce the same signals, and leaves the judgement to you.

```bash
python3 scripts/ai_tells.py BRIEF.md
python3 scripts/ai_tells.py --json task/ > signals.json
```

Pure standard library. No dependencies.

## Worked example

Run against ShopLite, a public Django take-home with twenty tasks. It is not linked on purpose: the public repo was later found to hide a code-execution loader, so don't clone it. The task set itself looks fine. A tidy input makes any skill look easy, so this one is deliberately a task set that reads as professional.

**Input:** the repo at HEAD, plus its `TASKS.md`.

**Output,** excerpted from the review the skill produced:

> **Verdict: Do not use as-is.** The repo at HEAD is not the assessment that `TASKS.md` describes. Nine of twenty tasks are now wholly or largely pre-answered inside the environment a candidate receives.
>
> | Severity | Check | Where | Finding |
> |---|---|---|---|
> | High | 01 | `NOTES.md:45-56` | An "Issues noticed" table names root cause, file and fix for BE-1, BE-3, BE-4, BE-8, BE-9 |
> | High | 01 | `6df50a6` | A complete frontend implementation is committed; FE-1 and FE-3 pass on an empty diff |
> | High | 01 | `apps/catalog/models.py:36` | `help_text="Internal purchase cost. Business-confidential."` is BE-9's answer in the source the solver is already reading |
> | High | 05 | whole repo | No verifier. The candidate writes the regression tests that prove their own fix |
> | High | 07 | BE-4 | "stock can never be oversold ... two customers at the same moment" has no graded case, and `select_for_update` is a no-op on the project's SQLite config |
>
> **BE-4's concurrency bullet cannot be satisfied on the stated stack (check 07).** The repo is SQLite, and Django's `select_for_update()` is a no-op there; a candidate who writes the correct row-locking checkout cannot demonstrate it, and one who writes a plain `transaction.atomic()` looks identical. This is the one genuinely senior requirement in the backend track and it is the one with no possible graded case.
> *Smallest fix:* reduce the bullet to "explain your approach in NOTES.md", or add a Postgres service and a `TransactionTestCase` with two threads.
>
> **Evidence**
>
> | Probe | Result |
> |---|---|
> | BE-1: two adds of qty 1 | cart quantity = **1** (bug live) |
> | BE-3: stock 2, POST quantity 10 | cart quantity = **10** (oversell live) |
> | BE-9: anonymous `GET /api/products/` | exposes `cost_price`, `is_active`, `created_at`, `updated_at` |
> | BE-8: list page with 31 products | **6 queries** - flat, no N+1, the stated defect is already fixed |
>
> **Noted, not flagged**
>
> - **Check 04** - nothing to flag because there is no verifier to be vacuous. The 16 existing tests assert real behaviour; they are narrow, not false.
> - **Check 09** - `ai_tells.py` reports 37 signals, but 35 are typography and the two register hits are section headers. No structure-layer signal. Consistent with a typeset source, which the check names as a legitimate cause. Not a finding.
>
> **Verify, not defects:** `.gitignore` reserves `evaluator/` - "never share with candidates" - and that directory is not in this clone. If it holds a hidden suite, two findings soften considerably. I would want to see it before finalising.

The useful part is not that it found bugs. It is that the task reads as professional, the reference solution passes, and nine of twenty tasks are answered inside the repo the candidate is handed.

## What it will not do

- It does not decide whether text was machine-written. It flags and defers.
- It does not grade a solution. It reviews the task.
- It has no opinion on code style.
- It cannot see what an environment exposes at runtime - someone has to run the container and look.

## Licence

MIT.
