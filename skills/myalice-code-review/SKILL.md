---
name: myalice-code-review
description: Review a Myalice pull request, branch, commit, diff, uncommitted change, follow-up, or merge-readiness state. Use when the user asks to review, re-review, assess compatibility, inspect existing feedback, or decide whether Myalice code is safe to merge; do not use for implementing fixes unless the user separately requests implementation.
---

# Myalice code review

Read `../myalice-engineering/SKILL.md` completely and apply it, then read these
authoritative references completely before concluding:

- `../myalice-engineering/references/global-engineering-rules.md`
- `../myalice-engineering/references/myalice-workspace-rules.md`
- `../myalice-engineering/references/compatibility-review.md`

## Workflow

1. Identify the specification and trusted controlling instructions. For a PR,
   pin the refreshed target and head SHAs, establish the correct merge base or
   stacked parent, and preserve local changes.
2. Map the current project structure, owning modules, business flow, callers,
   contracts, tests, database operations, indexes, and comparable code before
   judging the diff.
3. Review Standards and Spec independently. Trace each requirement and existing
   behavior to implementation and tests; do not let one axis suppress findings
   from the other.
4. Run a minimal-design pass: determine whether the change is needed, whether
   existing code or platform behavior already solves it, and whether a smaller
   repository-aligned design removes duplication or speculative abstraction.
   Small size never excuses an incorrect ownership boundary or missing behavior.
   Include invariants, errors, ordering, configuration, and performance in the
   contract review. Ask what concrete complexity each new abstraction hides and
   whether removing it would make the owning code simpler without losing that
   benefit.
5. Scan existing reviews, threads, and replies. Reproduce or otherwise verify a
   concern before reporting it, distinguish introduced issues from pre-existing
   ones, and avoid duplicates.
6. Re-fetch before any authorized post. If the head changed, revalidate affected
   findings against the new SHA.
7. Match verification evidence to the reviewed revision, diff, and environment.
   Distinguish regressions from baseline failures, rerun checks invalidated by
   later edits, and independently inspect delegated findings and their evidence.
   Do not equate an agent's success report or static inspection with a passed
   runtime check. Tests must exercise behavior with independent expectations;
   flag arbitrary sleeps when a bounded observable condition is available.

## Completion

Report the purpose and data flow, reviewed scope, separate Standards and Spec
finding counts and highest priorities, the compatibility evidence required by
the reference, tests or checks actually run, unresolved decisions, structural
or behavioral impact, and every rule that was not applicable or could not be
verified. Post feedback only when the current message explicitly authorizes it.
