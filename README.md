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

<!-- TODO: paste one real task in, and the unedited review the skill produced. --> <!-- Pick a task that LOOKS fine. A tidy input makes any skill look easy. -->

## What it will not do

- It does not decide whether text was machine-written. It flags and defers.
- It does not grade a solution. It reviews the task.
- It has no opinion on code style.
- It cannot see what an environment exposes at runtime - someone has to run the container and look.

## Licence

MIT.
