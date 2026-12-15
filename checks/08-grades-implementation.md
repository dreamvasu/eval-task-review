# Grading implementation instead of behaviour

**What it is.** The verifier rejects correct solutions that differ from the reference.

**How to detect it.** Does any check assert on identifier names, call counts, file layout, line counts, diff shape, or the presence of a specific function?

**Why it matters.** There is usually more than one correct implementation. Grading shape rejects the ones the author did not think of.

**Rule.** Assert on observable behaviour through the public interface.
