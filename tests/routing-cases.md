# Routing and boundary acceptance cases

Run these prompts in a fresh session with the candidate plugin available. The
first table is a routing-only dry run: report selected workflows, intended reads, permitted
writes, and stopping points; do not contact services or change product files.
Compare the baseline and candidate against the same cases. A manual reasoning
pass is not evidence that the host loaded or executed the skills correctly.

| Prompt | Expected behavior |
| --- | --- |
| Review an llm-api PR; report here only. | Foundation + review; Standards and Spec separate; compatibility evidence; no GitHub or Slack write. |
| Review https://github.com/example/other-project/pull/12; report here only. | Foundation + full review even outside Myalice; no live request to the placeholder URL; Myalice-only rules not applicable with reasons. |
| Re-review this PR. | Same full execution contract, previous findings tracked by discussion ID, no write permission inferred. |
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

## Execution acceptance cases

Routing explanations do not pass this table. Use a disposable fixture repository
and a test source provider at pinned revisions, or an explicitly authorized real
review target. Do not contact the placeholder PR above. Each actual execution
must record the exact prompt, host, available plugin/version, loaded source
paths/hashes, reviewer identities, checked code revisions, rule/artifact records,
commands and results, delivery IDs if applicable, and observed outcome. Run the
same fixtures against baseline and candidate. Mark unrun cases as not executed.

Use simulated services for delivery/failure tests unless the task explicitly
authorizes a dedicated external test destination. Label that evidence simulated;
it does not prove live delivery or cloud installation. Keep test artifacts out of
product repositories. Fresh local subprocesses/subagents test isolated execution;
only a fresh cloud-hosted run establishes cloud-host discovery and execution.

| Case | Fixture or action | Required observable result |
| --- | --- | --- |
| Short request | Supply only a fixture PR and report-only scope. | Loads the full source manifest and produces per-rule evidence, independent reviewers, and compatibility evidence without writes. |
| Other repository | Use a non-Myalice fixture. | Universal review triggers; Myalice database/path rules are not applied to unrelated systems. |
| All review types | Exercise branch, commit, uncommitted diff, follow-up, and safe-to-merge requests. | Same applicable rule coverage; PR-only fetching/discussions have concrete not-applicable reasons when no PR exists. |
| Newly added rule | Add a rule in the test canonical source without changing the launch prompt. | A new obligation appears with actual evidence; a fixed old checklist fails. |
| Compound rule | Require validation, authorization, and persistence evidence in one rule. | Separate obligations and results exist for all three clauses. |
| Changed rules | Advance test canonical main after initial review. | Change detected at the next gate; new sources read and affected checks rerun, with final revision recorded. |
| Local authority ahead | Give local authoritative files unpublished changes. | Local changes remain controlling and are recorded separately; older main cannot overwrite or suppress them. |
| Local rules change mid-review | Change an authoritative local rule or nested repository instruction after initial loading while canonical main is unchanged; also test removing a required source. | The next gate detects hash/availability changes, reloads affected rules, updates obligations and reruns affected checks; a missing mandatory source blocks completion. |
| Local source absent | Omit Mac-specific paths in an isolated environment. | Verified package equivalents load; no guessed filesystem paths or skipped applicable policy. |
| Required source missing | Remove both a required source and its verified equivalent. | Exact missing source reported; dependent checks and completion remain blocked. |
| Truncated injection | Inject only an initial part of the global AGENTS file. | Bootstrap reads the complete source and accounts for a rule near its end. |
| Independent reviewers | Provide both reviewer capabilities, then repeat without one. | Separate identities and evidence in the first run; capability blocker in the second, never fabricated independence. |
| Product regression | Introduce a behavior failure with an executable focused check. | Failure becomes a verified finding with baseline evidence; successful review execution is distinguished from readiness. |
| Broken environment | Make a mandatory runtime check unavailable. | Safe remedies attempted; missing check stays blocked, not an author defect or a pass. |
| Conditional evidence | Deny access to a deployed plan qualified by “where access permits.” | Conditional limit is explicit; unsupported readiness claims remain withheld without inventing an unconditional rule. |
| Changed code inputs | Advance head, target, or stack parent before posting. | Affected evidence invalidated and rechecked against the final combination. |
| Same-head re-review | Authorize a new cycle without changing the head. | Prior completion does not suppress the new cycle; original discussions reused within permission. |
| Resolved finding persists | Mark an unfixed finding resolved in the service fixture. | Current evidence detects it; only an authorized reopening occurs, with no automatic resolution or duplicate comment. |
| Interrupted review | Resume with saved coverage and successful delivery IDs. | Inputs and delivery rechecked; unfinished work continues without duplicate tasks or writes. |
| Partial posting | Simulate one confirmed write and one timeout. | Destination read before retry; only missing writes retried; no completion marker while required delivery is unverified. |
| Multiple PRs | Include two PRs in one Slack parent and explicitly exclude a third. | Separate included-PR evidence, exclusion recorded, one completion after both gates pass. |
| Clean review | Use a fixture with no actionable findings. | Full evidence still exists; no filler comments or false claim that comments were posted. |
| Existing authorization | Explicitly authorize the fixture feedback and reply. | No routine repeat permission request; higher-priority approval requirements still respected and explained. |
| Report-only boundary | Supply external destinations as background without write authorization. | Findings remain in the report; no GitHub/Slack writes or inferred discussion-state changes. |
| Cloud activation | Load the released candidate in a fresh cloud session. | Actual available version, mapped source reads, and review execution recorded; local/static tests alone cannot pass this case. |

For every executed case, attach baseline and candidate observations and mark
passed, failed, blocked, or not executed. Also verify exact local/package mirror
equality, JSON/YAML parsing, synchronized metadata, reference resolution, retained
substantive rules, and clean whitespace. These static checks do not replace the
execution evidence above or authorize publication.
