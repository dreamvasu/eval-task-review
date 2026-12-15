# A free oracle in the environment

**What it is.** The solver can check its own answer without solving the problem.

**How to detect it.** Diff HEAD against the initial commit first - answers are more often added than written in. Then, from inside the environment, look for: existing tests that cover the defect, a slower-but-correct path to diff against, expectation or fixture files the solver can read, the answer stated in a docstring, comment or `help_text`, and anything in git history that contains the fix.

**Why it matters.** The task then measures persistence, not skill. A solver that can verify cheaply will brute-force until green.

**Example.** A task asks you to stop a confidential field leaking through an API. The model field's own `help_text` reads "Internal purchase cost. Business-confidential." The answer is in the source the solver is already reading.

**Not this.** A test suite that exists but does not cover the defect is fine, and is usually necessary - the solver needs to know it has not broken anything else.
