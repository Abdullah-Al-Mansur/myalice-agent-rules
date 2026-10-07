# Slack PR-review automation

Apply this workflow only to an explicitly configured Slack event-triggered
review task. It does not authorize ambient Slack scanning or unrelated writes.

## Eligibility

- Review a newly posted `alice-labs/llm-api` pull request once.
- For other configured repositories, review once when Abdullah Al Mansur is
  first mentioned in the parent post or its thread for a review purpose.
- Ignore unrelated mentions and messages without a verifiable pull-request URL.
- Treat each pull request independently when one Slack post contains multiple
  pull-request URLs.

## Before reviewing

1. Read the parent message and complete thread.
2. Search the configured pull-request channel for earlier posts containing the
   same pull-request URL.
3. Inspect existing GitHub reviews, inline comments, conversations, and author
   replies. Never repeat an existing concern.
4. If an earlier successful completion reply from this automation exists for
   the same pull request, skip it.
5. Ignore events authored by the automation and messages whose complete text is
   `commented`, `commented bhai`, `commented bro`, or `commented apu`.

The Slack completion reply is the processed marker. Do not require or add a
`codex-reviewed-once` GitHub label.

## Review and writes

- Apply the complete Myalice review workflow, including current project context,
  target/head pinning, existing-thread scanning, structure rules, database and
  effective-index analysis, tests, compatibility, Standards, and Spec.
- The saved event-task prompt must explicitly authorize the exact GitHub review
  comments and the single Slack completion reply for each eligible run.
- Post actionable inline GitHub comments only. Add a PR-wide comment only for a
  genuine PR-wide concern.
- If access, context, or review execution fails, do not post a completion reply.

## Completion reply

After the first successful review, choose the reply using an explicit mapping
for the author of the parent Slack PR post:

- Bangladeshi male: `commented bhai`
- Male who is not resident in Bangladesh: `commented bro`
- Bangladeshi female: `commented apu`
- Female who is not resident in Bangladesh: `commented`
- Unknown or unmapped: `commented`

Never infer gender or residency from a name, nationality, location, or
appearance. Use only the explicit user-ID mapping in `people.yml`. If one parent
post contains multiple eligible pull requests, post one completion reply only
after every pull request has been reviewed successfully.
