---
name: myalice-code-review
description: Review any pull request, branch, commit, diff, uncommitted change, follow-up, or merge-readiness state in any repository and local or cloud chat. Use for short PR requests, re-reviews, compatibility assessments, existing feedback, and safe-to-merge questions without requiring a skill name. Apply Myalice-specific rules only to Myalice work; do not implement fixes unless separately requested.
---

# Code review across repositories and chats

Every review request invokes the complete applicable workflow. A request that
only names a PR, repository, or posting destination does not reduce review depth.
This skill's name does not restrict it to Myalice repositories or a particular
chat, host, or client.

Read `../myalice-engineering/SKILL.md` and follow
`../myalice-engineering/references/review-execution.md` completely, preferring
the authoritative local equivalent where mapped. The execution contract owns
source freshness, rule and artifact coverage, independent Standards and Spec
reviewers, re-review cycles, authorization evidence, delivery, and completion;
the global rules define authorization itself. Load the contract's
required sources recursively, including compatibility; load workspace rules
only when applicable. Do not substitute this short entrypoint for those rules.

## Workflow

For a PR review or re-review, apply the [PR review chat section rule](../myalice-engineering/references/global-engineering-rules.md#pr-review-chat-section) when starting or resuming the review.

Apply the global “Design evidence for planning, implementation, and review” section independently against the base code and specification.

1. Identify the specification and trusted controlling instructions. For a PR,
   pin the refreshed target and head SHAs, establish the correct merge base or
   stacked parent, and preserve local changes.
2. Map the current project structure, owning modules, business flow, callers,
   contracts, tests, database operations, indexes, and comparable code before
   judging the diff.
3. Dispatch the independent Standards and Spec reviewers under the execution
   contract. Trace requirements and existing behavior to implementation and tests.
4. Run a minimal-design pass: determine whether the change is needed, whether
   existing code or platform behavior already solves it, and whether a smaller
   repository-aligned design removes duplication or speculative abstraction.
   Small size never excuses an incorrect ownership boundary or missing behavior.
   Include invariants, errors, ordering, configuration, and performance in the
   contract review. Ask what concrete complexity each new abstraction hides and
   whether removing it would make the owning code simpler without losing that
   benefit.
5. Reproduce or otherwise verify concerns and reconcile reviewer evidence under
   the execution contract, including existing discussion and final-state checks.
6. Match verification evidence to the reviewed revision, diff, and environment.
   Distinguish regressions from baseline failures, rerun checks invalidated by
   later edits, and independently inspect delegated findings and their evidence.
   Do not equate an agent's success report or static inspection with a passed
   runtime check. Tests must exercise behavior with independent expectations;
   flag arbitrary sleeps when a bounded observable condition is available.

## Completion

Own the task through authorized completion. Audit the source manifest and
rule/artifact coverage, close available gaps, and satisfy the execution
contract's separate review, readiness, and delivery gates. Report genuine
blockers without waiting for routine parent approval. Keep external writes
within the task's explicit authorization.
