# The brief claims more than the reference implements

**What it is.** A requirement in the brief has no graded case.

**How to detect it.** List every requirement sentence in the brief. For each, find the check that grades it. Any requirement without one is the defect.

**Why it matters.** A solver who implements the stated requirement can be marked wrong, and a solver who ignores it passes. Both directions corrupt the signal.

**Rule.** Every sentence in the brief gets a graded case, or it comes out of the brief.
