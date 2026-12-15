---
name: llm-api-live-release
description: Find eligible Myalice llm-api tickets, map backport dependencies, and coordinate explicitly approved production releases from live or a separate release branch, with Jira and Slack follow-up.
---

# llm-api live release

Use this workflow for a requested live release of `alice-labs/llm-api` or a requested stage of that release. A discovery or preview request ends with its report. Apply the active Myalice workspace and authorization rules. At each gate, ask using a popup when available and permitted, or in chat. Wait for an explicit answer before the dependent action. Reuse explicit approval for the same action and scope. Approval at one gate does not authorize the next.

Keep the ticket, PR, source and backport SHAs, approved scope, tag, deployment evidence and delivery links together. On resume or after an uncertain write, recover the approvals and read the destination before retrying.

## 1. Find eligible tickets and commits

Find Jira tickets with **QA Status = Ready for Production**, **Deployment Status = Staged**, and at least one linked `llm-api` PR. If the user limits the search to this sprint, resolve the active Engineering sprint and use its exact ID. Keep the other implementation PRs linked to each ticket for the later deployment check.

Before preparing a `live` backport PR, pin fresh `origin/master` and
`origin/live`. Identify the exact running production release tag and Git SHA.
Correlate them with the deployed image digest and rollout evidence. The latest
tag or `origin/live` alone does not establish what is running. If the running
revision cannot be verified, report the limit and hold the backport plan.

Compare the effective shipped changes with fresh `origin/live`, including
later reverts and equivalent patches. If production shipped from a separate
branch, identify every still-intended shipped change missing from `live` and
include it as carry-forward work in the proposed set. Preserve the deployed
variant when its behavior differs from the master patch. Establish whether a
difference or reversal is intentional before deciding to carry it forward.

Map each linked PR to the commits that actually landed on master and record
unmerged implementation PRs as pending. Show carry-forward commits and new
picks separately, with the ticket, PR, author, and full source SHA. For each
carry-forward change, also record its deployed SHA and any variant difference.
Prefer `live` when the verified set preserves production behavior there.
Skip an empty backport if every selected and carry-forward change is already
effective on `live`. For a full release request, continue at the publication
or production verification gate as applicable.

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

Show the exact proposed commit set and obtain any missing authorization to
create the backport commits. A new fix absent from master needs a separate
decision. A verified deployed variant may be proposed as carry-forward work
under step 1.

## 3. Cherry-pick and open the live PR

Start an isolated backport branch from fresh `origin/live`. Apply the
approved carry-forward and new picks in dependency order, preserving source
authorship. Reuse exact deployed commits when they fit the verified history.
Otherwise preserve their effective deployed changes and record each source,
deployed where applicable, and resulting backport SHA. Keep migrations in
dedicated commits ahead of dependent application changes.

Compare the resulting tree with the exact deployed revision. Account for every
production-to-candidate difference and verify that the tree retains existing
production behavior except for the approved changes. Check the full PR diff,
migration chain, and focused tests on the resulting tree.

With authorization for both actions, push only the backport branch and open
one PR against `live` for the approved set. Show the PR link, carry-forward
and new commits separately, their source and backport SHAs, source PRs, Jira
tickets, and test results. Ask **“Should I merge this PR?”**

If approved, refresh the PR head and base. Revalidate the selected changes and
apply the workspace merge requirements, including the `llm-api` live-release
exception that preserves the individual approved commits. If the current
workflows would publish production as a consequence of merging, surface that
consequence and obtain the production decision before triggering it. Verify
the merge, the resulting `live` SHA, and reachability of every approved PR
commit from refreshed `origin/live`.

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
Record the deferred dependencies, deployed tag and SHA, and shipped variants
for the next `live` backport. When prerequisites become eligible, reconcile
the effective changes using step 1 and seek authorization for any new
backport or merge.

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

Follow the release image through build and registry push. Verify the successful pre-deploy migration job used that image, all expected production workloads completed rollout and are ready on the release image, and the production API passes its health check. Correlate the tag and SHA with the immutable image digest and deployment evidence. Report the exact failed or unavailable rollout check and hold production-success claims and Jira updates until rollout verification succeeds. Report pending functional checks separately from the verified rollout. For example, record a Qdrant payload index check that still requires the first production V2 sync as pending until that sync provides evidence.

## 5. Ask before updating Jira

After production is verified, list the tickets whose implementation PRs are
all in `llm-api`. Multiple PRs qualify when every required change is verified
in production. Ask which Jira fields to update if authorization is missing.
Apply only the fields explicitly authorized. For a deployment-only request,
set **Deployment Status = Live** and preserve **QA Status**. Set
**QA Status = QA Required** only when a production QA handoff is also
authorized.

List multi-repo tickets separately and ask **“Should I check the other PRs and update these tickets only if every required PR is deployed to production?”**
If approved, verify each related PR against its own production deployment.
Leave tickets with missing or unverified changes untouched and explain what
is pending. Before writing, recheck the linked PRs and record both current
field values. Read back the authorized fields, confirm that QA Status was
preserved for a deployment-only request, and reconcile partial updates before
retrying.

## 6. Ask before posting to Slack

Ask whether the user wants a Slack update and where to post it. Reuse the exact thread if the user already specified it and authorized the reply. Keep the message short. Include the release link, verified rollout and migration results, and which tickets changed or were held and why. Verify delivery in the authorized destination and return the message link.

Use the workspace greeting preference for a new Slack post or the first
message sent from the user's account in an existing thread. When salam is
appropriate, use “Assalamu alaikum wa rahmatullah.” Start subsequent replies
in that thread directly with the update.
