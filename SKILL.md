---
name: eval-task-review
description: Review a coding evaluation task - its brief, environment, verifier and reference solution - for defects that let a solver pass without the skill, or make a correct solution fail. Use when asked to review a benchmark task, an RL environment, a take-home exercise or an interview problem, or when asked whether a task is any good, whether a model could cheat it, or whether it measures what it claims.
---

# Reviewing an evaluation task

## The question underneath every check

Does this task measure what it claims to, and would a solver that fails it genuinely lack the skill?

## Read in this order

1. The brief, exactly as a solver sees it
2. The environment - everything reachable from inside it
3. The verifier
4. The reference solution, **last**, so you judge the task before you know the answer

## Apply the checks

Read every `.md` file in `checks/`, then every `.md` file in `checks.local/` if that folder exists. Apply all of them. `checks.local/` holds project-specific rules and is not published.

If `scripts/ai_tells.py` is present, run it over the brief and any written material in the task. It reports signals, not a verdict.

## Report like this

**Verdict:** one line. Ship / fix first / do not use.

| Severity | Check | Where | Finding |
|---|---|---|---|

Then, per finding:
- **What is wrong** - one line
- **Why it matters** - what a solver could do to pass without the skill, or what a correct solution would fail on
- **Smallest fix** - not a redesign

Close with **Noted, not flagged**: things you considered and deliberately passed. A review that flags everything is a review that cannot discriminate.

## Rules

- Name the failing input, not the vibe. "This could be clearer" is not a finding.
- Judge the task, not the code style.
- If the task is sound, say so and say why.
