# Non-determinism

**What it is.** The same submission can produce different verdicts.

**How to detect it.** Unpinned dependencies, floating base-image tags, wall-clock or timezone dependence, unseeded randomness, network access at test time, reliance on filesystem or dict ordering, parallel tests sharing state.

**Why it matters.** A flaky verifier is worse than no verifier, because it teaches people to re-run until green.

**Also.** Exit code 137 is the container memory limit, not a crash. A task that OOMs under its own limit looks like a solver failure and is not.
