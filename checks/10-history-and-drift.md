# What arrived after the initial commit

**What it is.** The repo a solver receives is not the task the brief describes, because later commits added answers, finished work, or files that have nothing to do with the task.

**How to detect it.** Diff HEAD against the initial commit. Read every commit message and every file that is in HEAD but not in the first tree. Look for: a notes or TODO file naming root causes, completed implementations of tasks the brief still asks for, and any file that executes at import or on a management command.

**Why it matters.** A task can be sound at the commit it was written and worthless at the commit it ships. Candidates get HEAD.

**Example.** A brief asks the solver to find and fix a quantity bug. A `NOTES.md` added four commits later says which method is wrong and which operator to use.

**Smallest fix.** Ship from the commit the task was written against, not from the tip of the working branch.

**Not this.** Setup, fixtures and documentation a solver legitimately needs are not drift. The test is whether the addition answers a question the brief asks.
