---
name: llm-api-live-release
description: Find eligible Myalice llm-api tickets, backport approved master commits to live, and coordinate production releases, Jira updates, and Slack replies through explicit approval.
---

# llm-api live release

Use this workflow for a requested live release of `alice-labs/llm-api` or a requested stage of that release. A discovery or preview request ends with its report. Apply the active Myalice workspace and authorization rules. At each gate, ask using a popup when available and permitted, or in chat. Wait for an explicit answer before the dependent action. Reuse explicit approval for the same action and scope. Approval at one gate does not authorize the next.

Keep the ticket, PR, source and backport SHAs, approved scope, tag, deployment evidence and delivery links together. On resume or after an uncertain write, recover the approvals and read the destination before retrying.

## 1. Find eligible tickets and commits

Find Jira tickets with **QA Status = Ready for Production**, **Deployment Status = Staged**, and at least one linked `llm-api` PR. If the user limits the search to this sprint, resolve the active Engineering sprint and use its exact ID. Keep the other implementation PRs linked to each ticket for the later deployment check.

Refresh and pin `origin/master` and `origin/live`. Map each linked PR to the commits that actually landed on master, including squash or rebased commits. Record unmerged implementation PRs as pending. Compare master changes with live using patch equivalence and the current code. Account for later reverts on both branches. Surface an intentional reversal before proposing to restore it. Record each missing change's ticket, PR, full source SHA and author. If every selected change is already on live, skip the empty backport. For a full release request, determine whether those changes still need publication or production verification and continue at the corresponding gate.

## 2. Resolve prerequisites and select the backport

Check migration parents, code dependencies and semantic conflicts even when a cherry-pick applies cleanly. For each required extra commit, show its SHA, source PR link, author, Jira key and link when available, current eligibility, and the concrete dependency. Ask which extras to include if their tickets are ineligible or unverified. If the user declines a prerequisite, hold its dependents and continue with independent approved changes.

Show the exact proposed commit set and obtain any missing authorization to create the backport commits. A fix absent from master needs a separate decision.

## 3. Cherry-pick and open the live PR

Start an isolated backport branch from fresh `origin/live`. Cherry-pick the selected master changes in dependency order, preserving original authorship. Record each source SHA and resulting backport SHA. Keep migrations in dedicated commits ahead of dependent application changes.

Verify the exact commit list, full diff, migration chain and focused tests. With authorization for both actions, push only the backport branch and open its PR against `live`. Show the PR link, included source and backport commits, source PRs, Jira tickets and test results. Ask **“Should I merge this PR?”**

If approved, refresh the PR head and base, revalidate the selected changes and apply the workspace merge requirements. If commit-count or grouping rules conflict with preserving the approved commits, explain the conflict and ask before rewriting. If the current workflows would publish production as a consequence of merging, surface that consequence and obtain the production decision before triggering it. Verify the merge and resulting live SHA.

## 4. Ask before publishing production

After the merge, ask **“Should I create the production release from `live`?”** Show the proposed next production tag, exact live SHA and **all** changes since the previous production release, including unrelated changes already on live.

If approved, refresh `origin/live`, production tags and release history. Reconcile the exact tag, SHA and full delta with the approval. If they changed, present the revised scope for a decision. Follow the repository's current tag convention and publish the approved tag and GitHub release at the verified SHA. If one already exists, verify its target and finish only the missing authorized action.

Follow the release image through build and registry push. Verify the successful pre-deploy migration job used that image, all expected production workloads completed rollout and are ready on the release image, and the production API passes its health check. Correlate the tag and SHA with the immutable image digest and deployment evidence. Report the exact failed or unavailable check and hold production-success claims and Jira updates until verification succeeds.

## 5. Ask before updating Jira

After production is verified, list the tickets whose implementation PRs are all in `llm-api`. Multiple PRs qualify when every required change is verified in production. Ask whether to set **Deployment Status = Live** and **QA Status = QA Required** on the listed tickets.

List multi-repo tickets separately and ask **“Should I check the other PRs and update these tickets only if every required PR is deployed to production?”** If approved, verify each related PR against its own production deployment. Leave tickets with missing or unverified changes untouched and explain what is pending. Before writing, recheck the linked PRs and current fields. Read back both fields on every edited ticket and reconcile partial updates before retrying.

## 6. Ask before posting to Slack

Ask whether the user wants a Slack update and where to post it. Reuse the exact thread if the user already specified it and authorized the reply. Keep the message short. Include the release link, verified rollout and migration results, and which tickets changed or were held and why. Verify delivery in the authorized destination and return the message link.
