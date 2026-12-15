# Machine-written brief or reference

**What it is.** The brief, the reference solution or the task documentation looks generated rather than written by someone who did the work.

**How to detect it.** Run `scripts/ai_tells.py` over the brief and any prose in the task. It reports three layers of signal with line numbers: typography (em dashes, curly quotes, single-character ellipsis), register vocabulary, and structure (hard-wrapped paragraphs, a closing paragraph that restates).

**Read the output, do not act on it.** One signal is noise. Several of different layers on the same page is worth reading closely. The script emits no score and no verdict deliberately, because none of these signals is reliable alone and a number gets treated as truth however it is captioned.

**Why it matters for a task.** A generated brief tends to state the procedure (see check 02), describe requirements it has no case for (check 07), and describe a defect that is not the one the reference fixes. The signal is worth having because it points you at those checks, not because authorship itself is the problem.

**Not a finding on its own.** Legitimate causes: tool output and logs, text copied from a typeset source, translation, writing by non-native English speakers, anything pasted from a word processor, and prose a person edited heavily after generating. Say which of these you ruled out.
