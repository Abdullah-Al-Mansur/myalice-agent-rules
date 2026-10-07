---
name: myalice-implementation
description: Implement or modify code, tests, runtime configuration, migrations, or product repository files in a Myalice system. Use when the user asks to build, fix, refactor, optimize, or apply review feedback; do not use for a read-only review, diagnosis, plan, or agent-instruction authoring task.
---

# Myalice implementation

Read `../myalice-engineering/SKILL.md` completely and apply it, then read these
authoritative references completely before editing:

- `../myalice-engineering/references/global-engineering-rules.md`
- `../myalice-engineering/references/myalice-workspace-rules.md`

For implementation coordinated from the Myalice hub, apply
`../multi-repo-worktrees/SKILL.md` before editing.

## Workflow

1. Establish the requirement, acceptance criteria, affected repositories, and
   current structure. Trace the full data flow and every relevant caller before
   selecting the change point.
2. For a bug, reproduce the symptom with the smallest focused check when
   possible and identify the shared root cause. When reproduction is unavailable,
   use correlated runtime or source evidence and state the verification limit.
3. Choose the first safe solution that fully holds: remove an unnecessary
   change; reuse or extend an existing owner; use the language, database, or
   platform facility; use an existing dependency; otherwise add the minimum
   repository-aligned code. Do not add speculative abstractions, one-use
   factories, dependencies, or configuration.
4. Keep domain contracts explicit. Extend an API only when semantics overlap;
   otherwise retain separate domain behavior and extract only a genuinely
   shared low-level primitive.
5. When the user requests test-driven development, or a focused regression test
   is the clearest proof of a bug, establish the failing check before the fix.
   Otherwise add the meaningful tests required by the authoritative rules in the
   same change. Never reduce required coverage to a token single check.
6. Verify review suggestions against current code before applying them. Run the
   original scenario, focused tests, and proportionate repository checks; do not
   claim completion from inspection alone.

## Completion

Explain the end-to-end data flow, root cause when applicable, what changed and
stayed unchanged, tests and checks actually run, database round-trip and index
impact, compatibility limits, and any structure, architecture, behavior,
project-logic, or business-logic effect. Do not commit, push, or modify external
systems without exact current-message authorization.
