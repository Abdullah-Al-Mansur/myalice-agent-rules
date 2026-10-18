---
name: multi-repo-worktrees
description: Manage isolated Git worktrees for implementation tasks started from a Myalice hub, including detecting affected nested repositories, tracking task-to-repository mappings, coordinating repository-scoped subagents, and safely cleaning up completed worktrees. Use for code changes that may touch one or more repositories under the configured Myalice workspace; do not use for read-only questions or reviews that make no local changes.
---

# Multi-repository worktrees

Run implementation work from the configured Myalice workspace through isolated repository worktrees. Use the bundled manager instead of ad hoc `git worktree` commands so interrupted tasks remain discoverable and cleanup uses the same safety gates every time.

Manager:

```bash
python3 <skill-directory>/scripts/worktree_manager.py --workspace <myalice-workspace>
```

## Start

1. Run `discover` and inspect only the repositories plausibly connected to the request. Determine ownership from code, configuration, existing flows, and repository instructions; a shared word in a repository name is not enough.
2. Derive a short task slug from the ticket or outcome using lowercase letters, digits, dots, and hyphens. Reuse that slug for the full cross-repository task.
3. Before creating worktrees, inspect active mappings with `status`. Reuse a matching active task rather than creating a duplicate.
4. For every affected repository, fetch the required remote target branch when network authorization permits, resolve the actual base, and run `create` with an explicit base. Never assume all repositories use the same target branch.
5. Read the repository's own instructions from its source checkout before editing. Work only in the returned worktree path.

Example:

```bash
python3 <skill-directory>/scripts/worktree_manager.py \
  --workspace <myalice-workspace> \
  create \
  --task llm-123-analytics \
  --summary "Add conversation analytics" \
  --repo <myalice-workspace>/llm-api \
  --base origin/master
```

The manager creates `codex/<task>-<repo>` unless `--branch` supplies a different unique branch. It records mappings under `<myalice-workspace>/.worktrees/.state` and worktrees under `<myalice-workspace>/.worktrees`.

## Coordinate

- Give each affected repository one clear owner and one worktree. Use repository-scoped subagents concurrently when their changes are independent, passing the exact worktree path, base, scope, and relevant repository instructions.
- Keep cross-repository contracts explicit: identify the producer, consumers, compatibility order, and verification that spans repositories. Sequence work when one repository's contract must be known before another can implement safely.
- Do not let two agents edit the same worktree. Do not modify the source checkout while its task worktree is active.
- Apply "Explicit authorization for external and repository writes" in `../myalice-engineering/references/global-engineering-rules.md`, using its authoritative local equivalent when available. Worktree and local branch creation remain within the user's delegated workspace workflow; commits, pushes, PR changes, external writes, and discarding work require their own explicit task authorization under that rule.
- Run `status --task <slug>` before handoff, after interruption, and before cleanup so the recorded mapping and Git state remain the source of truth.

## Finish and clean up

1. Verify each repository using its established tests and checks, plus any required cross-repository compatibility check.
2. Account for every changed file and report any repository that remains unfinished or blocked.
3. Preserve completed work according to current authorization. When commit or push authorization is absent, keep the worktree active and report the exact missing action; never treat an app snapshot as the primary copy of valuable work.
4. Fetch the relevant base when needed, then run `cleanup --task <slug>`. Cleanup succeeds only when the worktree is clean and its HEAD is unchanged, reachable from its recorded base, or present on its configured upstream. It never force-removes a worktree or deletes its branch.
5. Archive auxiliary Codex tasks only after their worktrees pass cleanup. Keep the coordinating task visible unless the user explicitly requests its archival.

If a task is abandoned, retain its mapping and worktree until the user explicitly authorizes discarding its changes. An interrupted run is recoverable by running `status`; creating a replacement worktree is not the recovery path.
