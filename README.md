# Myalice Engineering Rules

Private source repository for the `myalice-engineering` skills-only plugin.

The plugin packages the owner's mandatory engineering rules for:

- code and pull-request review in any repository and local or cloud chat;
- implementation and merge-readiness work;
- diagnosis, implementation planning, and agent-instruction authoring;
- compatibility and behavior-contract analysis;
- Myalice repository structure, tests, migrations, and database operations;
- explicitly authorized initial and repeat Slack PR-review cycles.

## Source layout

```text
plugin.json
.codex-plugin/plugin.json
.agents/plugins/marketplace.json
skills/myalice-engineering/
  SKILL.md
  references/
skills/myalice-code-review/
  SKILL.md
skills/myalice-implementation/
  SKILL.md
skills/myalice-database-access/
  SKILL.md
  references/postgresql-pgadmin.md
skills/myalice-diagnosis/
  SKILL.md
skills/myalice-planning/
  SKILL.md
skills/myalice-agent-authoring/
  SKILL.md
skills/llm-api-live-release/
  SKILL.md
  agents/openai.yaml
skills/multi-repo-worktrees/
  SKILL.md
  scripts/worktree_manager.py
skills/tdd/
  SKILL.md
  agents/openai.yaml
  tests.md
  mocking.md
```

The root manifest is the portable Agent Plugins 1.0 manifest. The
`.codex-plugin` manifest is a synchronized compatibility overlay for Codex
clients that require it.

`myalice-engineering` is the shared policy foundation. Review routing covers any
repository; Myalice-specific implementation and domain rules remain conditional.
The focused skills add
task-specific workflows without copying the authoritative rules. They preserve
the useful minimal-design, evidence-first, root-cause, planning, and
progressive-disclosure practices that were previously spread across external
skills, while keeping Myalice rules and explicit task-scoped authorization in
control.

## Skill routing

| Task | Skill |
| --- | --- |
| Shared review policy and Myalice engineering rules | `myalice-engineering` |
| Any PR, branch, commit, diff, re-review, or merge-readiness review | `myalice-code-review` |
| Code, test, configuration, or migration change | `myalice-implementation` |
| Bug, incident, regression, or performance diagnosis | `myalice-diagnosis` |
| Design, architecture, migration, or implementation plan | `myalice-planning` |
| `AGENTS.md`, skill, plugin-instruction, or workflow authoring | `myalice-agent-authoring` |
| Every Myalice diagnosis and any PostgreSQL, MongoDB, or Qdrant inspection in staging or production | `myalice-database-access` |
| Isolated nested-repository changes | `multi-repo-worktrees` |
| Find llm-api production candidates, prepare a live backport, or coordinate an approved release | `llm-api-live-release` |

The default engineering workflows are self-contained within this plugin and do not require
Ponytail, Superpowers, or Matt Pocock's skill collection to be installed.

## Local authority and portable review execution

The `skills/llm-api-live-release/` directory mirrors the owner's local
`~/.codex/skills/llm-api-live-release/` byte for byte. To start with discovery,
ask “Use `$myalice-engineering:llm-api-live-release` to show this sprint's
eligible tickets.” Backport writes, merge, production publication, Jira updates
and Slack delivery each require authorization for that action.

The owner's local global/workspace AGENTS files and local review references are
authoritative. Change them first, then copy their complete contents exactly into
the package. The source map in
[`review-execution.md`](skills/myalice-engineering/references/review-execution.md)
identifies all mirrors and portable equivalents. Do not edit an installed cache
as an authoring source or overwrite an unpublished local rule with remote `main`.

The `skills/myalice-database-access/` directory mirrors the owner’s local
`~/.codex/skills/myalice-database-access/` directory byte for byte. Diagnosis loads
the skill at startup. For Qdrant, the skill lists the read-only collections
dashboard for each environment. For PostgreSQL and MongoDB, verify the client
route on the Mac before querying. Run any required tunnel command in a visible
iTerm2 tab so the owner can enter a key passphrase when prompted.

Every short review request loads the same execution contract, including current
canonical-main verification, a source manifest, a record for each rule, artifact
coverage, independent Standards and Spec reviewers, compatibility evidence, and
separate coverage/readiness/delivery gates. Freshness checks preserve controlling
local differences. Existing engineering requirements remain in their references;
the execution record proves their application instead of replacing them.

Local global instructions bootstrap this workflow across projects. The bootstrap
requires complete source reads because injected AGENTS content may be truncated.
On cloud or another machine, packaged references replace the named Mac paths.
The review skill remains implicitly invocable without product restrictions; the
host must still have the plugin available and load it. An unavailable mandatory
source or reviewer capability cannot silently become a successful review.

## Default workflows and optional capabilities

To use the optional TDD skill, type `Use $myalice-engineering:tdd to implement this ticket.`
On the owner's Mac, `$tdd` selects the standalone copy. The plugin's
`skills/tdd/` directory mirrors `~/.agents/skills/tdd/` byte for byte.
Both copies require explicit invocation. When interface design is in question,
the skill refers to the separate `codebase-design` skill.

Use the foundation plus the review workflow for any code review, and the
applicable Myalice workflow for other Myalice engineering tasks. The package
incorporates final-state verification, hypothesis-driven diagnosis, focused
test-first slices when appropriate, bounded asynchronous waiting, explicit
interface contracts, and behavior-based instruction validation. These practices
do not weaken the owner's test, structure, database, or authorization rules.

Disable overlapping standalone engineering workflows while validating this
package; retain their files for rollback. Keep specialist methods (research,
prototyping, TDD, design exploration, teaching, and setup helpers) separate and
explicit-only through `agents/openai.yaml`:

```yaml
policy:
  allow_implicit_invocation: false
```

Keep service and artifact plugins available for tasks that need them. Do not
bundle their tools or instructions into the default engineering skills, and do
not treat their availability as authorization for external reads or writes.

Local disabling uses Codex's `[[skills.config]]` entries; it does not delete
source files. Keep the universal review skill implicitly invocable. Changes to
local configuration are not cloud publication and do
not remove instructions already loaded in a running chat. Validate in new chats
before removing fallback copies. See `tests/routing-cases.md` for acceptance
cases and evidence expectations.

## Private installation and workspace publication

The repository includes the `myalice-private` marketplace catalog. Add it to a
local Codex installation with the repository's SSH URL:

```bash
codex plugin marketplace add \
  git@github.com:Abdullah-Al-Mansur/myalice-agent-rules.git \
  --ref main
```

Restart the ChatGPT desktop app, open Plugins, select **Myalice Private**, and
install **Myalice Engineering**. Test it in a new chat before publishing it.

For Git-managed cloud distribution, a workspace admin imports this private
repository through **Admin > Plugins > Add > Import marketplace**, selects
`main`, and configures access/installation for the intended roles. After an
authorized repository release, request **Sync now** and verify the import result.
Local configuration does not change workspace installation policy. See
[official workspace plugin management](https://learn.chatgpt.com/docs/enterprise/plugin-management).

For an update, validate the local sources and exact mirrors, bump both manifests,
and run the routing and execution cases. Commit, push, PR changes, plugin
installation, and workspace publication still need their applicable explicit
authorization. Then refresh the appropriate installations and verify the loaded
revision in fresh local and cloud sessions. A local file edit cannot establish
that an existing or unconfigured cloud chat uses the update. See
[instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
and [plugin configuration](https://developers.openai.com/plugins/build/plugins).

Use a short report-only launch request such as:

> Review [PR URL] using the complete review workflow and latest canonical main
> of Abdullah-Al-Mansur/myalice-agent-rules, preserving authoritative local
> overrides. Complete the rule-by-rule checks autonomously and report here only.

For an explicitly configured automation, keep eligibility, duplicate-task
prevention, exact Slack IDs, explicit author mapping, related PRs, cycle history,
completion wording/disclosure, and write permissions in its task prompt. Refer
to the shared workflow for methodology; do not copy a second checklist into it.

## Privacy

Keep this repository and its plugin private. Never add credentials, tokens, or
production data. The marketplace catalog contains no credentials; local Git and
workspace access remain independently authorized.
