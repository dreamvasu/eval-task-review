# The brief states the rule

**What it is.** The instructions spell out the procedure, so the solver follows steps instead of reasoning.

**How to detect it.** Numbered procedures, exact tie-breaks, named helper functions, or a sentence that reads like the commit message of the reference fix.

**Why it matters.** It converts a reasoning task into a transcription task.

**Ask.** Would some other check catch a violation of this rule anyway? If yes, the brief must not state it. A rule the brief *implies* is a fair lever; a rule it spells out is a giveaway.

**Not this.** Stating the *requirement* is necessary. Stating the *method* is the defect.
