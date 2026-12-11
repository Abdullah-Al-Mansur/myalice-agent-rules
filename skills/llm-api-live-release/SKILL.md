---
name: llm-api-live-release
description: Find eligible Myalice llm-api tickets, map backport dependencies, and coordinate explicitly approved production releases from live or a separate release branch, with Jira and Slack follow-up.
---

# llm-api live release

Use this workflow for a requested live release of `alice-labs/llm-api` or a requested stage of that release. A discovery or preview request ends with its report. Apply the active Myalice workspace and authorization rules. At each gate, ask using a popup when available and permitted, or in chat. Wait for an explicit answer before the dependent action. Reuse explicit approval for the same action and scope. Approval at one gate does not authorize the next.

Keep the ticket, PR, source and backport SHAs, approved scope, tag, deployment evidence and delivery links together. On resume or after an uncertain write, recover the approvals and read the destination before retrying.

## 1. Find eligible tickets and commits

Find Jira tickets with **QA Status = Ready for Production**, **Deployment Status = Staged**, and at least one linked `llm-api` PR. If the user limits the search to this sprint, resolve the active Engineering sprint and use its exact ID. Keep the other implementation PRs linked to each ticket for the later deployment check.

Refresh and pin `origin/master` and `origin/live`. Map each linked PR to the commits that actually landed on master, including squash or rebased commits. Record unmerged implementation PRs as pending. Compare master changes with live using patch equivalence and the current code. Account for later reverts on both branches. Surface an intentional reversal before proposing to restore it. Record each missing change's ticket, PR, full source SHA and author. If every selected change is already on live, skip the empty backport. For a full release request, determine whether those changes still need publication or production verification and continue at the corresponding gate.

## 2. Resolve prerequisites and select the backport

Trace direct and transitive migration and code dependencies. Compare with the
intended release base even when a cherry-pick applies cleanly. Distinguish a
patch conflict from an actual compile-time, runtime, data, or deployment
prerequisite. When the selection needs extra commits or conflicts, report each
requested change and each implicated commit with its full SHA, source PR link,
author, Jira key and link, current Jira status, QA Status, Deployment Status,
eligibility, and the concrete dependency or conflict. Mark unavailable values
as unverified. Show which requested changes can ship independently.

Use a popup or chat to ask which option to take. Offer to hold the affected
changes until the prerequisites are ready, include explicitly approved
prerequisites, or prepare only the requested changes on a **separate release
branch** and defer the other commits. Offer the separate-branch option only for
changes shown to work without the deferred commits. A clean cherry-pick alone
cannot establish that. Check the affected flows and run focused tests against
the proposed release base. If a required behavior still depends on a deferred
commit, hold that change and continue with any independent approved changes.

Evaluate migration prerequisites separately. Before recommending inclusion,
verify the full revision chain against the proposed release base, the commit's
schema and data effects, the supported upgrade path, compatibility with
workloads that run before and during rollout, and recovery or rollback. Check
whether the prerequisite is migration-only. Report any bundled application
changes as separate scope for the decision. Keep migration changes in dedicated
commits ahead of dependent application changes. Report the evidence and any
risks before taking a migration. Ask for explicit approval to include an
ineligible or unverified migration prerequisite. Hold the dependent changes
if migration safety cannot be established or the prerequisite is declined.

Show the exact proposed commit set and obtain any missing authorization to create the backport commits. A fix absent from master needs a separate decision.

## 3. Cherry-pick and open the live PR

Start an isolated backport branch from fresh `origin/live`. Cherry-pick the selected master changes in dependency order, preserving original authorship. Record each source SHA and resulting backport SHA. Keep migrations in dedicated commits ahead of dependent application changes.

Verify the exact commit list, full diff, migration chain and focused tests. With authorization for both actions, push only the backport branch and open its PR against `live`. Show the PR link, included source and backport commits, source PRs, Jira tickets and test results. Ask **“Should I merge this PR?”**

If approved, refresh the PR head and base, revalidate the selected changes and apply the workspace merge requirements. If commit-count or grouping rules conflict with preserving the approved commits, explain the conflict and ask before rewriting. If the current workflows would publish production as a consequence of merging, surface that consequence and obtain the production decision before triggering it. Verify the merge and resulting live SHA.

### Separate release branch

For the separately approved option, start an isolated branch from the
verified currently deployed production commit. Check the current repository
and deployment workflows for support of a production tag at a commit outside
`live`. If the workflow cannot publish that commit, report the blocker.
Show the proposed branch, base SHA, exact selected commits, and any approved
migration prerequisites. Preserve source authorship and map each source SHA to
its backport SHA. Verify the full diff, migration chain, and focused checks
for build and affected behavior on that branch. Push only after the user
authorizes pushing that branch. For a conflict that needs a fix absent from
master, get a separate decision before changing the patch.

Use that branch's verified head at the production approval gate in step 4.
Record the deferred dependencies and the out-of-branch release so a later
release from `live` can account for the shipped changes. When prerequisites
become eligible, reconcile the branches by effective changes and seek
authorization for any new backport or merge. Before a later production
release, check that its full delta preserves the still-intended changes
shipped from the separate branch or explicitly accounts for their removal.

## 4. Ask before publishing production

Once the selected changes are verified on `live` or the approved separate
release branch, ask **“Should I create the production release from this branch?”**
Name the branch, proposed next production tag, exact release SHA, exact
currently deployed production SHA, and **all** changes between them. Include any
unrelated changes, deferred prerequisites, and production image expected from
that SHA. Approval to prepare or push the branch does not authorize the tag
or release.

If approved, refresh the chosen branch, `origin/live`, the deployed revision,
production tags and release history. Reconcile the exact tag, release SHA,
deployed SHA and full delta with the approval. If they changed, present the
revised scope for a decision. Follow the repository's tag convention and publish the
approved tag and GitHub release at the verified SHA. If one already exists,
verify its target and finish only the missing authorized action.

Follow the release image through build and registry push. Verify the successful pre-deploy migration job used that image, all expected production workloads completed rollout and are ready on the release image, and the production API passes its health check. Correlate the tag and SHA with the immutable image digest and deployment evidence. Report the exact failed or unavailable check and hold production-success claims and Jira updates until verification succeeds.

## 5. Ask before updating Jira

After production is verified, list the tickets whose implementation PRs are all in `llm-api`. Multiple PRs qualify when every required change is verified in production. Ask whether to set **Deployment Status = Live** and **QA Status = QA Required** on the listed tickets.

List multi-repo tickets separately and ask **“Should I check the other PRs and update these tickets only if every required PR is deployed to production?”** If approved, verify each related PR against its own production deployment. Leave tickets with missing or unverified changes untouched and explain what is pending. Before writing, recheck the linked PRs and current fields. Read back both fields on every edited ticket and reconcile partial updates before retrying.

## 6. Ask before posting to Slack

Ask whether the user wants a Slack update and where to post it. Reuse the exact thread if the user already specified it and authorized the reply. Keep the message short. Include the release link, verified rollout and migration results, and which tickets changed or were held and why. Verify delivery in the authorized destination and return the message link.

Use the workspace greeting preference for a new Slack post or the first
message sent from the user's account in an existing thread. When salam is
appropriate, use “Assalamu alaikum wa rahmatullah.” Start subsequent replies
in that thread directly with the update.
