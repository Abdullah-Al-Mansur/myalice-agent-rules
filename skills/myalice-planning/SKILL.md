---
name: myalice-planning
description: Design or plan a Myalice implementation, refactor, migration, rollout, or cross-repository change. Use when the user asks for an approach, architecture, breakdown, decision, or implementation plan without yet asking for code changes.
---

# Myalice planning

Read `../myalice-engineering/SKILL.md` completely and apply it, then read these
authoritative references completely:

- `../myalice-engineering/references/global-engineering-rules.md`
- `../myalice-engineering/references/myalice-workspace-rules.md`

## Workflow

Apply the global “Design evidence for planning, implementation, and review” section when comparing designs.

1. Establish the problem, desired behavior, acceptance criteria, non-goals,
   compatibility constraints, and decisions that belong to the user.
2. Inspect the current project structure, ownership, domain model, end-to-end
   flow, similar implementations, tests, database operations, indexes, and
   deployment boundaries. Plan from current evidence, not remembered structure.
3. Compare viable designs and choose the smallest focused solution that is safe
   and maintainable: reuse existing owners first, then native platform or
   database behavior, then existing dependencies, and add new abstractions only
   when a current concrete need justifies them.
4. Define the proposed data flow and module seams. Keep public interfaces small,
   responsibilities cohesive, domain behavior explicit, and shared primitives
   lower-level than the consumers that use them. Include invariants, errors,
   ordering, configuration, and performance expectations in each affected
   contract. Test an abstraction by asking what concrete complexity returns if
   it is removed; do not add a layer that merely forwards the same interface.
5. Break work into dependency-ordered steps. Parallelize only truly independent
   repositories or tasks; keep producer-consumer contract changes sequenced.
6. Include tests, compatibility, database round-trip and index analysis,
   security, observability, rollout, rollback, and verification. Do not create
   design documents, branches, commits, or tickets unless explicitly requested.

## Completion

Provide the recommended design, alternatives rejected and why, simple end-to-end
data flow, affected files and owners, ordered implementation and verification
steps, risks, and explicit user decisions. Mark assumptions and inaccessible
evidence instead of filling gaps with invented requirements.
