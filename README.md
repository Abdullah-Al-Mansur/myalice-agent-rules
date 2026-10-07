# Myalice Engineering Rules

Private source repository for the `myalice-engineering` skills-only plugin.

The plugin packages the owner's mandatory engineering rules for:

- code and pull-request review;
- implementation and merge-readiness work;
- compatibility and behavior-contract analysis;
- Myalice repository structure, tests, migrations, and database operations;
- Slack-triggered one-time pull-request review automation.

## Source layout

```text
plugin.json
.codex-plugin/plugin.json
skills/myalice-engineering/
  SKILL.md
  references/
skills/multi-repo-worktrees/
  SKILL.md
  scripts/worktree_manager.py
```

The root manifest is the portable Agent Plugins 1.0 manifest. The
`.codex-plugin` manifest is a synchronized compatibility overlay for Codex
clients that require it.

## Privacy

Keep this repository and its plugin private. Never add credentials, tokens, or
production data. Installing or enabling the plugin in local Codex, ChatGPT Work,
or Codex Cloud is intentionally outside this repository's setup.
