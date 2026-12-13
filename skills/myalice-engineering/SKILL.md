---
name: myalice-engineering
description: Load Abdullah Al Mansur's mandatory engineering rules for every code review in any repository or local/cloud chat, and for Myalice implementation, diagnosis, planning, or agent authoring. Pair with myalice-code-review for any PR, branch, commit, diff, re-review, or merge-readiness request; apply Myalice-specific rules only to Myalice work.
---

# Myalice engineering foundation

The owner's local rule files are authoritative; the repository and packaged
references distribute exact mirrors. System, developer, safety, permission, and
explicit task instructions remain higher priority. Optional skills cannot
weaken these rules. Do not overwrite unpublished local rules from a package.

## Load the applicable rules

1. For every code review in any repository or chat, read
   `references/review-execution.md` first. On the owner's machine, use the
   authoritative `references/review-execution.md` in their Codex home when
   present. Follow its source mappings, recursive source manifest, canonical
   `main` freshness checks, and local-authority precedence before reviewing.
2. Read `references/global-engineering-rules.md` completely for every task,
   using the authoritative local equivalent when available. An injected
   excerpt does not replace a complete read.
3. Read `references/myalice-workspace-rules.md` completely for Myalice work.
   On cloud/other machines use the packaged equivalent through the execution
   contract's mappings; the absence of a Mac path is not a reason to skip it.
   For a linked ticket chat, apply [Ranked ticket chat routing](references/myalice-workspace-rules.md#ranked-ticket-chat-routing)
   when work starts, at verified milestones, on resume, and in the authorized
   local Myalice sidebar sync.
4. For every review, read `references/compatibility-review.md` completely,
   preferring the authoritative local file through the execution contract's mapping.
5. For explicitly authorized Slack review tasks, read
   `references/slack-pr-review-automation.md`, preferring the authoritative
   local equivalent through the same mappings. Do not load it for unrelated work.

Use the focused workflow entrypoint that matches the task:

- `myalice-code-review` for PRs, branches, commits, diffs, re-reviews, and merge
  readiness in any repository, including short requests and non-Myalice work;
- `myalice-implementation` for code or configuration changes;
- `myalice-diagnosis` for bugs, incidents, regressions, and performance issues;
- [myalice-database-access](../myalice-database-access/SKILL.md) for every
  Myalice diagnosis and before any live Myalice database inspection, including
  one reached during review, planning, or implementation. Apply the local
  source mapping in the workspace rules;
- `myalice-planning` for implementation or architecture plans;
- [llm-api-live-release](../llm-api-live-release/SKILL.md) when asked to find
  llm-api production release candidates, prepare a live backport, or coordinate
  a production release and its follow-up;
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

Do not continue the dependent review from remembered or partially loaded rules.
If a required reference has no readable verified equivalent, report the exact
missing source and block the dependent check and complete-review claim.

## Foundation behavior

- Keep one authoring source per rule and exact distribution mirrors. Focused
  skills route to the execution contract instead of duplicating its methodology.
- Prefer a repository's current structure and existing code over a remembered
  pattern or an external skill's default workflow.
- Verify outcomes against the final artifacts, not intended edits or an agent's
  completion claim. Record the checked revision/state, actual results, and any
  remaining limit; do not repeat expensive checks whose evidence remains valid.
- Apply "Explicit authorization for external and repository writes" in the
  global rules as the single definition of authorization for every workflow.

## Completion

State which packaged rules were applicable, which were not applicable, and why.
For reviews, meet `references/review-execution.md`; for other tasks, meet the
focused workflow's completion contract. Local edits and a prepared package do
not establish cloud publication, installation, or fresh-session execution.
