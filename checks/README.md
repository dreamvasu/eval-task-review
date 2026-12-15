# Checks

One file per check. `eval-task-review` reads every `.md` here, then every `.md` in `checks.local/` if it exists.

To add your own, copy this shape:

```markdown
# <short name>

**What it is.** One or two sentences.

**How to detect it.** What to open, what to look for.

**Why it matters.** What a solver could do, or what a correct solution would fail on.

**Example.** One concrete instance.

**Not this.** What looks similar and is fine.
```

Keep each file short. Every extra line is one more thing a tool follows too literally.

`checks.local/` is gitignored - put client-specific or contract-specific rules there so they never reach the public repo.
