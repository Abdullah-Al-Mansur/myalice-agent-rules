#!/usr/bin/env python3
"""Create, track, inspect, and safely remove task-scoped Git worktrees."""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Sequence


DEFAULT_WORKSPACE = Path(os.environ.get("MYALICE_WORKSPACE", Path.cwd()))
TASK_PATTERN = re.compile(r"^[a-z0-9][a-z0-9.-]{0,63}$")
SKIP_DIRECTORIES = {
    ".git",
    ".worktrees",
    ".venv",
    "VENV",
    "node_modules",
    "vendor",
}


class ManagerError(RuntimeError):
    pass


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def run_git(
    cwd: Path,
    *args: str,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["git", "-C", str(cwd), *args],
        check=False,
        capture_output=True,
        text=True,
    )
    if check and result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip()
        raise ManagerError(f"git {' '.join(args)} failed in {cwd}: {detail}")
    return result


def is_within(path: Path, parent: Path) -> bool:
    return path == parent or parent in path.parents


def validate_workspace(raw: str) -> Path:
    workspace = Path(raw).expanduser().resolve()
    if not workspace.is_dir():
        raise ManagerError(f"workspace does not exist: {workspace}")
    return workspace


def validate_task(task: str) -> str:
    if not TASK_PATTERN.fullmatch(task):
        raise ManagerError(
            "task must be 1-64 lowercase letters, digits, dots, or hyphens"
        )
    return task


def slug(value: str) -> str:
    normalized = re.sub(r"[^a-z0-9.-]+", "-", value.lower()).strip("-.")
    if not normalized:
        raise ManagerError(f"cannot derive a safe slug from {value!r}")
    return normalized[:64]


def metadata_root(workspace: Path) -> Path:
    return workspace / ".worktrees" / ".state"


def worktrees_root(workspace: Path) -> Path:
    return workspace / ".worktrees"


def manifest_path(workspace: Path, task: str) -> Path:
    return metadata_root(workspace) / f"{validate_task(task)}.json"


@contextmanager
def task_lock(workspace: Path, task: str):
    root = metadata_root(workspace)
    root.mkdir(parents=True, exist_ok=True)
    lock_path = root / f".{validate_task(task)}.lock"
    with lock_path.open("a+") as lock_file:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)


def load_manifest(workspace: Path, task: str) -> dict[str, Any]:
    path = manifest_path(workspace, task)
    if not path.is_file():
        raise ManagerError(f"task mapping does not exist: {task}")
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ManagerError(f"cannot read task mapping {path}: {exc}") from exc
    if data.get("task") != task or not isinstance(data.get("worktrees"), list):
        raise ManagerError(f"invalid task mapping: {path}")
    return data


def save_manifest(workspace: Path, task: str, data: dict[str, Any]) -> None:
    root = metadata_root(workspace)
    root.mkdir(parents=True, exist_ok=True)
    destination = manifest_path(workspace, task)
    file_descriptor, temporary_name = tempfile.mkstemp(
        dir=root,
        prefix=f".{task}.",
        suffix=".tmp",
    )
    try:
        with os.fdopen(file_descriptor, "w") as temporary_file:
            json.dump(data, temporary_file, indent=2, sort_keys=True)
            temporary_file.write("\n")
        os.replace(temporary_name, destination)
    except Exception:
        try:
            os.unlink(temporary_name)
        except FileNotFoundError:
            pass
        raise


def resolve_repo(workspace: Path, raw: str) -> Path:
    candidate = Path(raw).expanduser()
    if not candidate.is_absolute():
        candidate = workspace / candidate
    repo = candidate.resolve()
    if not is_within(repo, workspace):
        raise ManagerError(f"repository is outside workspace: {repo}")
    if is_within(repo, worktrees_root(workspace)):
        raise ManagerError(f"source repository cannot be a managed worktree: {repo}")
    if not (repo / ".git").exists():
        raise ManagerError(f"not a Git repository: {repo}")
    run_git(repo, "rev-parse", "--show-toplevel")
    return repo


def discover_repositories(workspace: Path, max_depth: int) -> list[dict[str, str]]:
    repositories: list[dict[str, str]] = []
    for current, directories, _files in os.walk(workspace):
        current_path = Path(current)
        depth = len(current_path.relative_to(workspace).parts)
        if (current_path / ".git").exists():
            branch = run_git(
                current_path,
                "branch",
                "--show-current",
                check=False,
            ).stdout.strip()
            repositories.append(
                {
                    "name": current_path.name,
                    "path": str(current_path.resolve()),
                    "branch": branch or "(detached)",
                }
            )
            directories[:] = []
            continue
        directories[:] = [
            directory
            for directory in directories
            if directory not in SKIP_DIRECTORIES and not directory.startswith(".")
        ]
        if depth >= max_depth:
            directories[:] = []
    return sorted(repositories, key=lambda item: item["path"])


def default_base(repo: Path) -> str:
    remote_head = run_git(
        repo,
        "symbolic-ref",
        "--quiet",
        "--short",
        "refs/remotes/origin/HEAD",
        check=False,
    ).stdout.strip()
    candidates = [remote_head, "origin/master", "origin/main", "master", "main", "HEAD"]
    for candidate in candidates:
        if not candidate:
            continue
        result = run_git(repo, "rev-parse", "--verify", f"{candidate}^{{commit}}", check=False)
        if result.returncode == 0:
            return candidate
    raise ManagerError(f"cannot resolve a base commit for {repo}")


def validate_branch(repo: Path, branch: str) -> str:
    result = run_git(repo, "check-ref-format", "--branch", branch, check=False)
    if result.returncode != 0:
        raise ManagerError(f"invalid branch name: {branch}")
    return branch


def create_worktree(args: argparse.Namespace) -> dict[str, Any]:
    workspace = validate_workspace(args.workspace)
    task = validate_task(args.task)
    with task_lock(workspace, task):
        return create_worktree_locked(args, workspace, task)


def create_worktree_locked(
    args: argparse.Namespace,
    workspace: Path,
    task: str,
) -> dict[str, Any]:
    repo = resolve_repo(workspace, args.repo)
    repo_name = slug(repo.name)
    base = args.base or default_base(repo)
    base_commit = run_git(repo, "rev-parse", "--verify", f"{base}^{{commit}}").stdout.strip()
    branch = validate_branch(repo, args.branch or f"codex/{task}-{repo_name}")
    worktree = (worktrees_root(workspace) / task / repo_name).resolve()
    if not is_within(worktree, worktrees_root(workspace).resolve()):
        raise ManagerError(f"unsafe worktree path: {worktree}")

    path = manifest_path(workspace, task)
    if path.exists():
        manifest = load_manifest(workspace, task)
    else:
        manifest = {
            "version": 1,
            "task": task,
            "summary": args.summary or "",
            "status": "active",
            "created_at": now(),
            "updated_at": now(),
            "worktrees": [],
        }

    for entry in manifest["worktrees"]:
        if entry["repo_path"] == str(repo) and entry["status"] == "active":
            return entry

    if worktree.exists():
        raise ManagerError(f"worktree destination already exists: {worktree}")
    if run_git(repo, "show-ref", "--verify", f"refs/heads/{branch}", check=False).returncode == 0:
        raise ManagerError(f"branch already exists: {branch}")

    worktree.parent.mkdir(parents=True, exist_ok=True)
    run_git(repo, "worktree", "add", "-b", branch, str(worktree), base)
    entry = {
        "repo": repo.name,
        "repo_path": str(repo),
        "worktree_path": str(worktree),
        "branch": branch,
        "base_ref": base,
        "starting_commit": base_commit,
        "status": "active",
        "created_at": now(),
    }
    manifest["worktrees"].append(entry)
    manifest["status"] = "active"
    manifest["updated_at"] = now()
    if args.summary and not manifest.get("summary"):
        manifest["summary"] = args.summary
    save_manifest(workspace, task, manifest)
    return entry


def worktree_state(entry: dict[str, Any]) -> dict[str, Any]:
    worktree = Path(entry["worktree_path"])
    state: dict[str, Any] = {**entry, "exists": worktree.is_dir()}
    if not worktree.is_dir():
        return state
    state["head"] = run_git(worktree, "rev-parse", "HEAD", check=False).stdout.strip()
    state["current_branch"] = run_git(
        worktree,
        "branch",
        "--show-current",
        check=False,
    ).stdout.strip()
    porcelain = run_git(worktree, "status", "--porcelain", check=False).stdout
    state["clean"] = not bool(porcelain.strip())
    state["changes"] = porcelain.splitlines()
    upstream = run_git(
        worktree,
        "rev-parse",
        "--abbrev-ref",
        "--symbolic-full-name",
        "@{upstream}",
        check=False,
    )
    state["upstream"] = upstream.stdout.strip() if upstream.returncode == 0 else None
    return state


def status(args: argparse.Namespace) -> list[dict[str, Any]]:
    workspace = validate_workspace(args.workspace)
    if args.task:
        manifests = [load_manifest(workspace, validate_task(args.task))]
    else:
        root = metadata_root(workspace)
        manifests = []
        for path in sorted(root.glob("*.json")) if root.is_dir() else []:
            manifests.append(load_manifest(workspace, path.stem))
    output: list[dict[str, Any]] = []
    for manifest in manifests:
        output.append(
            {
                **manifest,
                "worktrees": [worktree_state(entry) for entry in manifest["worktrees"]],
            }
        )
    return output


def is_ancestor(repo: Path, ancestor: str, descendant: str) -> bool:
    return (
        run_git(
            repo,
            "merge-base",
            "--is-ancestor",
            ancestor,
            descendant,
            check=False,
        ).returncode
        == 0
    )


def retention_reason(worktree: Path, entry: dict[str, Any], head: str) -> str | None:
    if head == entry["starting_commit"]:
        return "unchanged"

    base = run_git(
        worktree,
        "rev-parse",
        "--verify",
        f"{entry['base_ref']}^{{commit}}",
        check=False,
    )
    if base.returncode == 0 and is_ancestor(worktree, head, base.stdout.strip()):
        return f"reachable from {entry['base_ref']}"

    upstream = run_git(worktree, "rev-parse", "--verify", "@{upstream}^{commit}", check=False)
    if upstream.returncode == 0 and is_ancestor(worktree, head, upstream.stdout.strip()):
        return "present on upstream"
    return None


def cleanup(args: argparse.Namespace) -> dict[str, Any]:
    workspace = validate_workspace(args.workspace)
    task = validate_task(args.task)
    with task_lock(workspace, task):
        return cleanup_locked(args, workspace, task)


def cleanup_locked(
    args: argparse.Namespace,
    workspace: Path,
    task: str,
) -> dict[str, Any]:
    manifest = load_manifest(workspace, task)
    selected = set(args.repo or [])
    matched = False

    for entry in manifest["worktrees"]:
        if entry["status"] != "active":
            continue
        if selected and entry["repo"] not in selected and entry["repo_path"] not in selected:
            continue
        matched = True
        worktree = Path(entry["worktree_path"]).resolve()
        root = worktrees_root(workspace).resolve()
        if not is_within(worktree, root):
            raise ManagerError(f"refusing cleanup outside managed root: {worktree}")
        if not worktree.is_dir():
            raise ManagerError(f"managed worktree is missing; inspect before reconciling: {worktree}")

        state = worktree_state(entry)
        if not state["clean"]:
            raise ManagerError(f"worktree has uncommitted changes: {worktree}")
        if state["current_branch"] != entry["branch"]:
            raise ManagerError(
                f"worktree branch changed from {entry['branch']} to "
                f"{state['current_branch'] or '(detached)'}: {worktree}"
            )
        reason = retention_reason(worktree, entry, state["head"])
        if reason is None:
            raise ManagerError(
                f"worktree has commits not retained by its base or upstream: {worktree}"
            )

        source_repo = Path(entry["repo_path"])
        run_git(source_repo, "worktree", "remove", str(worktree))
        entry["status"] = "removed"
        entry["removed_at"] = now()
        entry["removed_head"] = state["head"]
        entry["retained_by"] = reason
        save_manifest(workspace, task, manifest)

    if selected and not matched:
        raise ManagerError(f"no active worktree matched: {', '.join(sorted(selected))}")

    if all(entry["status"] == "removed" for entry in manifest["worktrees"]):
        manifest["status"] = "complete"
        task_directory = worktrees_root(workspace) / task
        try:
            task_directory.rmdir()
        except OSError:
            pass
    manifest["updated_at"] = now()
    save_manifest(workspace, task, manifest)
    return manifest


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description=__doc__)
    root.add_argument("--workspace", default=str(DEFAULT_WORKSPACE))
    commands = root.add_subparsers(dest="command", required=True)

    discover = commands.add_parser("discover", help="list nested Git repositories")
    discover.add_argument("--max-depth", type=int, default=3)

    create = commands.add_parser("create", help="create and record one task worktree")
    create.add_argument("--task", required=True)
    create.add_argument("--summary")
    create.add_argument("--repo", required=True)
    create.add_argument("--base")
    create.add_argument("--branch")

    inspect = commands.add_parser("status", help="inspect recorded task worktrees")
    inspect.add_argument("--task")

    remove = commands.add_parser("cleanup", help="safely remove completed worktrees")
    remove.add_argument("--task", required=True)
    remove.add_argument("--repo", action="append")
    return root


def main(argv: Sequence[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.command == "discover":
            result: Any = discover_repositories(
                validate_workspace(args.workspace),
                args.max_depth,
            )
        elif args.command == "create":
            result = create_worktree(args)
        elif args.command == "status":
            result = status(args)
        elif args.command == "cleanup":
            result = cleanup(args)
        else:
            raise ManagerError(f"unsupported command: {args.command}")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except ManagerError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
