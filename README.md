# Myalice Engineering Rules

Private source repository for the `myalice-engineering` skills-only plugin.

The plugin packages the owner's mandatory engineering rules for:

- code and pull-request review;
- implementation and merge-readiness work;
- diagnosis, implementation planning, and agent-instruction authoring;
- compatibility and behavior-contract analysis;
- Myalice repository structure, tests, migrations, and database operations;
- Slack-triggered one-time pull-request review automation.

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
skills/myalice-diagnosis/
  SKILL.md
skills/myalice-planning/
  SKILL.md
skills/myalice-agent-authoring/
  SKILL.md
skills/multi-repo-worktrees/
  SKILL.md
  scripts/worktree_manager.py
```

The root manifest is the portable Agent Plugins 1.0 manifest. The
`.codex-plugin` manifest is a synchronized compatibility overlay for Codex
clients that require it.

`myalice-engineering` is the shared policy foundation. The focused skills add
task-specific workflows without copying the authoritative rules. They preserve
the useful minimal-design, evidence-first, root-cause, planning, and
progressive-disclosure practices that were previously spread across external
skills, while keeping Myalice rules and current-message authorization in
control.

## Skill routing

| Task | Skill |
| --- | --- |
| Shared Myalice policy and authorization | `myalice-engineering` |
| PR, branch, commit, diff, or merge-readiness review | `myalice-code-review` |
| Code, test, configuration, or migration change | `myalice-implementation` |
| Bug, incident, regression, or performance diagnosis | `myalice-diagnosis` |
| Design, architecture, migration, or implementation plan | `myalice-planning` |
| `AGENTS.md`, skill, plugin-instruction, or workflow authoring | `myalice-agent-authoring` |
| Isolated nested-repository changes | `multi-repo-worktrees` |

The focused workflows are self-contained within this plugin and do not require
Ponytail, Superpowers, or Matt Pocock's skill collection to be installed.

## Default workflows and optional capabilities

Use the foundation plus the applicable Myalice workflow by default. The package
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
source files. Changes to local configuration are not cloud publication and do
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

To make the packaged skills available in ChatGPT Work and Codex cloud, a
workspace admin opens ChatGPT Plugins, selects **Personal**, opens the plugin's
three-dot menu, selects **Publish**, and grants access to the intended workspace
roles. Workspace publication is private and does not grant access to this or any
other GitHub repository. Authorize private source repositories separately.

For an update, bump the plugin version, push the private repository, refresh the
marketplace installation, test it, and publish the updated workspace package.

## Privacy

Keep this repository and its plugin private. Never add credentials, tokens, or
production data. The marketplace catalog contains no credentials; local Git and
workspace access remain independently authorized.
