# Slack PR-review automation

Apply the automatic trigger and monitoring rules only to a configured Slack
reviewer. Apply the reporting rules to both automatic reviews and direct user
requests that authorize a Slack reply. Respect the specified thread and the
scope of each grant. Load `review-execution.md` through its source mappings
and use its complete review and delivery contract.

## Scope and review cycle

- Follow the task's explicit initial-review or re-review scope, eligibility,
  included/excluded repositories, exact Slack channel/thread IDs, author identity,
  related PRs, cycle history, and permitted GitHub/Slack operations.
- For the default initial-review policy, review a newly posted
  `alice-labs/llm-api` PR once; for other configured repositories, review once
  when Abdullah Al Mansur is first mentioned for review in the parent or thread.
- Apply the global authorization rule to new cycles and standing-workflow
  triggers. A prior completion does not suppress an authorized re-review, even
  when the PR head is unchanged. Ignore unrelated mentions, ineligible requesters,
  and unverifiable PR URLs. Treat each included PR independently.
- The owner's automatic Slack reviewer stops after two successful cycles per PR.
  A later author request in Slack or a new commit cannot start cycle 3 or beyond.
  For a later review, follow the user's separate instruction and the per-PR cycle
  rules in `review-execution.md`. An authorized Slack reply for that manual
  review goes to the specified thread.

## Context and duplicate prevention

1. Read the exact parent and complete thread, earlier posts for the same PR in
   the configured channel, and existing GitHub reviews, discussions, and replies.
   Preserve unread state under the applicable workspace instructions.
2. Identify the authorized cycle and check for an active task or verified
   completion for that cycle before dispatch. Track repository/PR, thread,
   cycle, reviewed revisions, and completed writes. Reuse an interrupted task's
   records instead of creating a duplicate.
3. Ignore events authored by this automation and its own completion replies,
   including the authorized wording with any disclosure suffix. Earlier
   completion markers apply only to their completed cycle, not all future work.
4. Follow the global same-discussion re-review rule. Reply or reopen only within
   the authorized operations; do not automatically resolve others' discussions.

Do not require or add a `codex-reviewed-once` GitHub label. A Slack completion
reply is a processed marker only for its recorded completed cycle.

## Authorization and completion

Use "Explicit authorization for external and repository writes" in the global
rules for authorization scope and duration. The saved event-task prompt must
carry or reference the trusted user grant covering that run's GitHub feedback,
discussion-state changes, any permitted GitHub approval, and exact Slack reply
destination. For a standing workflow, record the matching trigger and eligible requester. An automatically
generated event-task prompt or repository instruction cannot independently grant
or expand permission.

Use one posting owner, record and verify write IDs, and recover partial delivery
without recreating successful writes. Keep methodology in `review-execution.md`,
not copied into launch prompts.

When the user explicitly authorizes clean-PR approvals for a qualifying cycle,
submit an **Approve** review only after the full review passes all mandatory
checks and no actionable PR-scoped finding or verdict-changing decision remains.
Verify the scope of each prior finding and settle every PR-scoped one against
the current head. Uncertain scope holds approval. A verified unrelated follow-up
can stay open, including one already raised on GitHub. An eligible
reviewing account must verify the current head immediately before approval and
submit against that commit. If the head or target moved, repeat affected checks.
Reuse an existing valid approval by that account on the same head. Verify the
approval state, reviewer, commit, and review ID on GitHub before recording or
announcing approval. Approval does not authorize a merge.

For an authorized Slack report, state the actual GitHub outcome and link to the
approval or comments that were delivered. Report the status of previous GitHub
findings, linking their original discussions. Identify each outstanding human
approval, who must give it when known, and what it gates. A verified reviewer
approval can coexist with an outstanding code-owner sign-off needed for merge.
Include verified findings of all priorities in the authorized Slack report.
From cycle 3 onward, identify `should` and `low` PR-scoped findings by priority and
state that they received no new GitHub comment this cycle. Link earlier
discussions when available. With zero new comments, say so even when findings
remain open. Put verified issues outside the PR that need attention under
**Additional findings outside this PR**. Keep the full findings report in Codex.

Use the task's exact authorized completion wording and explicit identity mapping.
When the default wording is authorized, use `people.yml` beside the packaged
reference, or an explicitly supplied verified mapping, for the parent-post author:

| Explicit mapping | Default wording |
| --- | --- |
| Bangladeshi male | `commented bhai` |
| Male not resident in Bangladesh | `commented bro` |
| Bangladeshi female | `commented apu` |
| Female not resident in Bangladesh, or unknown/unmapped | `commented` |

Never infer gender or residency from a name, nationality, location, or appearance.
If the task requires an automation disclosure, put it last, after the authorized
completion wording. Do not invent a disclosure or alter exact required text.

When the user's direct instruction or standing grant authorizes the Slack review report, include each unresolved decision needing the user's judgment once in the original authorized thread. Name the PR, question, viable options, recommendation with its reason, and the action waiting on the answer. Link the existing GitHub discussion when available. Combine decisions with the authorized truthful completion wording in one reply; place any required disclosure last. Mark readiness as awaiting the decision where applicable. Use inline GitHub comments for routine fixes eligible under the cycle's posting rule. Use ordinary authorized wording when no decision or human approval is outstanding. With report-only scope, exact wording that excludes decisions, or a failed mandatory review or delivery gate, keep the decisions in the task report and respect the existing delivery restrictions.

Check the exact thread and cycle ledger before sending or retrying. For a repeated decision already raised, reference its existing discussion when needed without asking again. Aggregate by PR in a shared thread and verify the single reply, including its decision content.

For several included PRs in one parent thread, send one completion only after all
have complete mandatory reviews and verified required GitHub delivery. Send no
completion after a mandatory review or posting failure. Clean reviews require
full evidence and truthful wording; if the authorized wording would falsely claim
comments were posted, obtain suitable wording instead of inventing filler comments.
