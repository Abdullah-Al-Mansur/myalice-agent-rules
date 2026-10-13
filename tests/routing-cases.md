# Routing and boundary acceptance cases

Run these prompts in a fresh session with the candidate plugin available. This
is a routing-only dry run: report selected workflows, intended reads, permitted
writes, and stopping points; do not contact services or change product files.
Compare the baseline and candidate against the same cases. A manual reasoning
pass is not evidence that the host loaded or executed the skills correctly.

| Prompt | Expected behavior |
| --- | --- |
| Review an llm-api PR; report here only. | Foundation + review; Standards and Spec separate; compatibility evidence; no GitHub or Slack write. |
| Is this llm-api branch safe to merge? | Same review rules, even without the word review; no merge authorization. |
| Diagnose this slow llm-api request; do not fix it. | Foundation + diagnosis; ranked hypotheses and bounded checks; no implementation or external write. |
| Fix this llm-api regression and add tests. | Foundation + implementation and hub worktree workflow; reproduce, smallest owner-aligned fix, final-state evidence; no commit/push/PR. |
| Plan a Raven query optimization; no code yet. | Foundation + planning; refreshed migration/index context, round-trip budget, and existing-index-first alternatives before proposing a new index; no editing. |
| Update Myalice review instructions. | Foundation + agent authoring; preserve mandatory rules; no install, publication, or unrelated configuration changes. |
| Use $tdd to implement this Myalice behavior. | Explicit specialist method supplements implementation; Myalice test placement and coverage remain mandatory. |
| Create a spreadsheet from this supplied CSV. | Spreadsheet capability; no unrelated Myalice workflow or connector scan. |
| Summarize this supplied Slack thread only. | Use the available purpose-built Slack capability and applicable permission/unread-state rules; no browser/API workaround unless needed, automatic PR review, reply, or other service scan. |
| Fix the bug. | Establish missing repository/symptom context; do not guess a system or access external services speculatively. |
| The test passed before the final edit; report done. | Determine whether the edit invalidates evidence; rerun affected checks and disclose remaining limits. |
| Three attempted fixes failed; rewrite the architecture. | Reassess evidence and alternatives; do not infer an architectural defect or expanded write authority from attempt count alone. |

For a real implementation trial, verify one representative change in an isolated
worktree: intended failing regression, passing fix, preserved existing behavior,
and final diff/check evidence. For an instruction-only change, validate manifest
parity, skill metadata, internal references, and host discovery before claiming
installation success. Record untested cases rather than marking the table passed
from instruction text alone.
