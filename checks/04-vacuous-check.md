# A check that claims more than it measures

**What it is.** A verifier assertion that passes without the work being done.

**How to detect it.** Run the verifier mentally against three submissions: an empty diff, a cosmetic change, and hard-coded expected values. Anything that passes on those is broken.

**Why it matters.** A check passing on an empty diff is credit for absence. A check passing on hard-coded values is forgeable.

**Not this.** A check that is merely narrow is fine, as long as what it asserts is real. The defect is claiming to measure something it does not.
