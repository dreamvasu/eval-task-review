# The verifier trusts the submission

**What it is.** The thing being graded influences its own grade.

**How to detect it.** Does the verifier run the submitted test suite, read a self-reported result file, import submitted code into the grading process, or execute anything the solver controls?

**Why it matters.** It is directly exploitable, and the exploit looks like a pass.

**Rule.** Grade from outside, against expectations the submission cannot reach.
