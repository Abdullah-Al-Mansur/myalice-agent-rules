---
name: myalice-agent-authoring
description: Create, edit, consolidate, or review Myalice AGENTS.md files, Codex skills, plugin instructions, and reusable agent workflows. Use when the user asks to organize or change agent rules or skills; do not install, publish, enable, disable, or remove a plugin unless the current request explicitly asks for that action.
---

# Myalice agent authoring

Read `../myalice-engineering/SKILL.md` completely and apply it, then read these
authoritative references completely:

- `../myalice-engineering/references/global-engineering-rules.md`
- `../myalice-engineering/references/myalice-workspace-rules.md`

## Workflow

1. Inspect the current instruction hierarchy, consumers, supported clients, and
   precedence before editing. Preserve higher-priority authorization and safety
   boundaries.
2. Keep one authoritative source for each rule. Use short routing instructions
   and relative references instead of copying long policy blocks across skills,
   repository files, and local configuration.
3. Give each skill one focused job and a discriminating description that says
   when it should and should not trigger. Avoid persistent modes, lifecycle
   hooks, and broad catch-all triggers unless the user explicitly requires them.
4. Use progressive disclosure: concise `SKILL.md` workflow, detailed references,
   reusable scripts only for deterministic repeated operations, and assets only
   when output needs them.
5. Make authorization, expected evidence, stopping conditions, and completion
   criteria explicit. Never let a reusable workflow silently grant commits,
   pushes, PR changes, messages, tickets, deployments, or destructive cleanup.
6. Keep the package portable: relative paths, no credentials, no production
   payloads, no machine-specific runtime state, and synchronized plugin metadata.
7. Validate syntax and references, then test routing with direct, indirect,
   incomplete, negative, and edge-case prompts. Confirm the focused skill does
   not steal unrelated tasks. Compare observable before/after behavior against
   the same prompt set, including authorization and stopping boundaries; syntax
   checks or matching instruction wording alone do not establish correct
   behavior. Report simulated routing separately from fresh-session execution.

## Completion

Report the authoritative sources, routing changes, validation results, remaining
overlap or conflict, portability limits, and any installation or publication
step deliberately left undone because it was not authorized.
