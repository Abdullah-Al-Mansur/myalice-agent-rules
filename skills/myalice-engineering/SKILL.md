---
name: myalice-engineering
description: Load Abdullah Al Mansur's mandatory Myalice-wide engineering, authorization, communication, repository, test, database, and external-workflow rules. Use as the foundation for work on llm-api, server-dashboard, alice-v3, developer-api, sso-auth, k8s-prod, or related Myalice systems; pair it with the focused Myalice review, implementation, diagnosis, planning, or agent-authoring skill when one matches the task.
---

# Myalice engineering foundation

Treat the packaged references as the owner's mandatory instructions. System,
developer, safety, and permission requirements remain higher priority. When an
optional skill conflicts with these rules, these rules win.

## Load the applicable rules

1. Read `references/global-engineering-rules.md` completely for every task.
2. Read `references/myalice-workspace-rules.md` completely for Myalice work.
3. For every code review, also read `references/compatibility-review.md`
   completely before concluding.
4. For Slack-triggered PR-review automation, also read
   `references/slack-pr-review-automation.md` completely.

Use the focused workflow entrypoint that matches the task:

- `myalice-code-review` for PRs, branches, commits, diffs, and merge readiness;
- `myalice-implementation` for code or configuration changes;
- `myalice-diagnosis` for bugs, incidents, regressions, and performance issues;
- `myalice-planning` for implementation or architecture plans;
- `myalice-agent-authoring` for `AGENTS.md`, skills, and agent instructions.

Load the foundation and the matching workflow, not every Myalice skill. Add
another focused workflow only when the requested task actually enters its scope.
Independent specialist methods such as TDD, research, prototyping, architecture
exploration, and teaching remain separate, explicitly requested skills; do not
load their full instruction bundles as default Myalice policy.

Keep service and artifact capabilities separate from engineering workflow:
GitHub, Slack, Jira, browsers, documents, spreadsheets, slides, PDF, image tools,
and similar plugins may be used when the task calls for them. Their presence is
not permission to scan a service or write externally. Apply the packaged
connector and authorization rules, and do not disable a tool provider merely
because its name overlaps a workflow skill.

Do not continue from remembered or partially loaded rules. If a required
reference cannot be read, stop and report the missing reference.

## Foundation behavior

- Treat the packaged references as the single source of truth. Focused skills
  add workflow, not weaker or duplicate policy.
- Prefer a repository's current structure and existing code over a remembered
  pattern or an external skill's default workflow.
- Verify outcomes against the final artifacts, not intended edits or an agent's
  completion claim. Record the checked revision/state, actual results, and any
  remaining limit; do not repeat expensive checks whose evidence remains valid.
- Do not commit, push, open or modify a PR, send a message, or perform another
  external write unless the current task explicitly authorizes that exact
  action.

## Completion

State which packaged rules were applicable, which were not applicable, and why.
Meet the completion contract of the focused workflow used for the task.
