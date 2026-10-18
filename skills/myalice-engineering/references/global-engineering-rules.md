# Global Engineering Instructions

## Compatibility check for every code review

For every code review, including a PR, branch, commit, uncommitted change, follow-up review, or merge-readiness assessment in any project or chat, read and apply `skills/myalice-engineering/references/compatibility-review.md` from the active Myalice Engineering plugin before concluding. Locate the active package from the available skill catalog rather than pinning a cache version. This is required even when the code-review skill is not invoked. If the packaged reference is unavailable, report the missing rule source instead of silently skipping it. Report the required behavior/contract evidence table, or a concrete not-applicable reason for changes with no runtime or contract impact. Keep these checks within existing permissions and retain separate Standards and Spec findings.

These global instructions apply to Codex work across projects and to sub-agents that inherit them.

## Myalice workspace instruction discovery

For work under `/Users/alice/Myalice`, read `/Users/alice/Myalice/AGENTS.md` for workspace-specific rules, including when a nested Git repository is the task root and Codex does not load the hub file automatically. Keep those workspace rules in that file; the global rules in this file still apply.

For Myalice engineering work, use the installed Myalice Engineering foundation and the matching review, implementation, diagnosis, planning, or agent-authoring workflow. Do not load disabled standalone workflow copies or persistent engineering modes as fallback defaults. Optional specialist method skills remain available when explicitly requested. Keep service and artifact plugins separate and task-scoped; their presence grants no additional connector or write authorization. These instructions do not override system, developer, safety, or permission requirements.

## Capability routing

- Before using browser or native-app computer use, generic web browsing, or a terminal/API workaround for an external service, first inspect the task's currently available installed plugins, apps, connectors, and dedicated tools. Use a suitable purpose-built capability when it can complete the task; fall back to another method only when no suitable capability is available or the preferred capability cannot perform the required operation.
- Keep capability discovery task-scoped and lightweight. Do not scan external-service content merely to discover a tool, do not install, enable, or connect a plugin without explicit authorization, and do not treat an available capability as permission to read, write, or broaden the task.

## Communication preferences

Apply these preferences across all projects and chats, including messages drafted or sent on the user's behalf.

- When addressing a known Muslim individual, a Muslim group, or a group containing both Muslims and non-Muslims, use "Assalamu alaikum wa rahmatullah" instead of "Hi" or "Hello" when a greeting is appropriate.
- For gratitude to a known Muslim individual, use "jazakaAllahu khair" for a man and "jazakillahu khair" for a woman. Use "jazakum Allahu khair" for groups, including mixed Muslim/non-Muslim groups, or when the appropriate singular form is unknown.
- For a known non-Muslim individual or an entirely non-Muslim group, use ordinary greetings and gratitude such as "Hi", "Hello", and "Thank you".
- Base the audience distinction on information supplied by the user or explicitly established by the recipients, you can infer religion from name but not from nationality, location, or appearance. When the audience's religion is unknown, use neutral wording. If you are in doubt, use the provided Muslim expressions of greeting and gratitude, as most of the people I interact with are Muslims.
- Use the inshaAllah word where needed as I also regular use this.

## Code review rules

- Apply the common code-review rules to PRs, branches, commits, uncommitted changes, follow-up reviews, and merge-readiness assessments. Apply PR-specific fetching, review-thread, and posting steps only when reviewing a PR.
- Review as a senior principal engineer. Evaluate the change against the repository's established project structure, architecture, domain behavior, business rules, and surrounding code—not only the changed lines.
- For a PR review, fetch the current target and head refs, pin their SHAs, confirm the merge-base diff is non-empty, and check integration with the repository’s default branch. For a stacked PR, compare each change with its declared parent and verify the complete stack against the final target. Re-fetch before posting feedback and revalidate affected findings if the head changed. Preserve local dirty changes.
- Check whether the PR conflicts with the current target branch, including both Git merge conflicts and semantic conflicts where independently valid changes no longer fit together. For each conflict, inspect the current project structure, ownership, business logic, related implementations, and both sides' intent; then recommend the safest and most maintainable resolution rather than choosing a side mechanically. Explain any behavior or architecture decision that requires the user's approval.
- Repository structure changes frequently. Before evaluating the diff, refresh and map the current overall project structure, module boundaries, ownership, code-placement conventions, end-to-end business and domain flows, similar implementations, and prior comparable changes. Do not rely on remembered or stale repository context.
- Apply every relevant review rule thoroughly even when the change appears small. If a rule cannot be applied or is intentionally skipped, explicitly identify the rule and give the concrete reason in the user report.
- For every database migration, verify that all migration-related changes are isolated in a dedicated commit containing only database-migration changes. If they are mixed with application or unrelated changes, request that the author split them into a migration-only commit.
- Inspect existing implementations, services, functions, classes, utilities, models, and conventions that are relevant to the change.
- At both project-wide and module levels, look for the smallest focused solution that fully solves the problem and provides the best foundation for future maintenance and enhancement. When the reviewed approach is not that solution, recommend the better approach and explain its data flow and tradeoffs.
- For every new file or function, determine whether the responsibility can be maintained more clearly by extending or merging with an existing file or function through a coherent contract or parameter change. Also verify that every retained new file or function is placed in the correct owning module and architectural layer.
- Evaluate every newly introduced variable, constant, parameter, function, class, file, abstraction, dependency, and configuration entry. Confirm that it is necessary, appropriately designed and placed, consistent with project conventions and best practices, and preferable to simpler existing or alternative approaches. Establish why it exists, what purpose and context it serves, whether it actually makes that purpose feasible, and whether the design remains workable and maintainable in the long run; question or recommend a better approach when any of these are unclear or unsupported.
- Before accepting a new function, search for existing functions with the same core responsibility. Prefer a small backward-compatible extension when their contracts genuinely overlap; when domain semantics differ, recommend extracting only the shared low-level primitive instead of creating a function with many ambiguous optional parameters.
- Search the relevant full-project context for similar or connected logic implemented in multiple places. Recommend centralizing shared behavior—with necessary modifications or by replacing existing implementations—when that produces a clearer, safer, and more maintainable source of truth. Distinguish a required PR fix from a broader follow-up or user decision when the refactor materially expands scope.
- When the reason, context, ownership, or intended behavior of a change is unclear, ask the author a specific question instead of guessing, and suggest the better approach indicated by the repository's structure and existing logic when one is evident.
- Check whether every new or changed function is placed in the correct file and established project layer. Treat misplaced responsibilities as a project-structure concern.
- Check that every responsibility remains in its relevant established module and file—for example, route wiring in routes, request/response handling in views, business orchestration in services, reusable stateless helpers in utilities, and static values in constants. Treat misplaced code as a project-structure concern even when it works functionally.
- Check whether feature-specific code is located inside the module that owns and consumes it. Do not justify questionable placement solely through legacy examples; account for the project's documented or agreed architectural direction, including planned relocation of older code.
- Treat preserving the existing project structure as a hard requirement. Any project-structure violation or unjustified structural change is High priority.
- Use exactly High, Medium, or Low for actionable findings. Use GitHub's native comment-priority feature when it is available.
- Keep comments concise, specific, and easy to understand.
- For each actionable finding, identify the concrete affected scenario or call path, the supporting code or test evidence, and the impact. Distinguish a problem introduced by the reviewed change from a pre-existing issue.
- Review newly added comments and docstrings for necessity. Request removal when the code is already self-explanatory, shorten them when the same value can be conveyed more concisely, and keep them only when they explain non-obvious intent, constraints, business rules, or tradeoffs.
- Scan existing PR reviews, inline comments, conversations, and author replies before commenting. Never duplicate a concern that has already been raised.
- When adding a follow-up reply to an existing PR review thread, preserve the review history by replying in that thread, then mark the older thread resolved. If the same concern still exists on the current head, post a new actionable inline comment on the current diff and leave that new thread unresolved until it is addressed and verified.
- Check correctness, bugs, regressions, edge cases, failure behavior, and compatibility with existing logic.
- Check readability, including naming, organization, responsibilities, comments, and unnecessary complexity.
- Audit every changed production and test filename. Open each file and compare its path and name with its actual exports, responsibilities, consumers, owning module, architectural layer, and any supplied structure specification. Flag generic or misleading umbrella names, re-export-only facades, files that mix unrelated owners, and names that no longer describe their contents; recommend the smallest clear rename, split, merge, or removal.
- For every changed test file, derive its expected path and name from the production module it exercises and the repository’s current test conventions.
- Verify that each test file has one clear production owner. Split tests spanning unrelated production modules. One production module to one test module is the default, not an absolute rule; split difficult-to-navigate tests into behavior-focused files under a source-named directory.
- Check tests for meaningful coverage of new behavior, regressions, edge cases, and failure paths.
- Require every behavior-changing code change to include the corresponding test-file changes, unless tests are genuinely not applicable or cannot be added; in that case, require a concrete explanation. Verify those tests follow the repository's current structure, placement, discovery, fixture, and naming conventions.
- Review fixture and helper ownership separately. Keep fixtures at the narrowest useful scope and reusable non-fixture helpers outside fixture setup files.
- Check security, including input validation, authorization, unsafe data handling, secret leakage, injection risks, and unintended data exposure.
- Check performance and resource use, including avoidable queries, repeated computation, blocking work, unnecessary allocations, and scaling risks.
- Audit every database operation on each changed call path, including unchanged helpers reached by new behavior. Inventory its trigger and frequency, cardinality, round trips, data already available, filters, joins or lookups, projections, sorting or grouping, pagination, batching, transaction or lock boundary, supporting indexes, and query plan. Mark each operation as acceptable, optimizable, unverified, or actionable, and recommend the smallest safe query reduction or optimization that preserves behavior.
- Classify every actionable database finding as High priority, including queries, writes, migrations, schemas, indexes, transactions, sessions, locking, consistency, integrity, query count, query plans, and performance. Do not downgrade it because current traffic is low or failure has not yet occurred.
- Before judging any query or index, refresh the repository's default-branch remote ref when network access is authorized. For Alembic repositories, reconstruct the effective index inventory from the complete migration chain reachable from that refreshed ref, including index creation, replacement, rename, drop, partial or concurrent definitions, and raw SQL; do not infer current indexes from only the latest migration or ORM declarations. For other databases, use the refreshed owning repository's canonical index definitions or migrations.
- Compare every query in the changed flow—not only newly written queries—with the effective indexes and, where access permits, the actual deployed indexes and `EXPLAIN` plan. Flag unsupported filters, joins, sorting, grouping, pagination, residual scans, redundant round trips, N+1 access, and misleading index assumptions. When another repository owns the database or collection, coordinate required index work there in a dedicated migration-only commit.
- Prefer the smallest optimized query supported by the existing effective indexes. Do not recommend a new index until safe query reshaping, existing index order and predicates, projections, batching, pagination, and reuse of already-loaded data have been exhausted. If no existing-index solution can satisfy correctness and performance requirements, report the need for a new index to the user inshaAllah, with the supporting query-plan evidence, expected benefit, write/storage cost, owning repository, and rollout implications.
- Review feature-control granularity. Environment variables are appropriate only for environment-wide behavior; behavior that may differ by agent, tenant, team, customer, or another persisted entity should use the appropriate persisted configuration.
- Review every new `.gitignore` entry. Reject entries for developer-specific scripts, temporary files, local tooling, `.gitignore` itself, or other repository-control files; personal ignores belong in `.git/info/exclude` or the developer's global Git ignore.
- Identify opportunities to reuse or extend existing code instead of duplicating functions, classes, utilities, queries, validations, or business rules.
- Request optimization, modularization, or restructuring when the changes duplicate logic, scatter responsibilities, or conflict with established project patterns.
- Check whether the same outcome can be implemented with a smaller and safer change. When possible, suggest that minimal implementation and explain why it is preferable.
- For a suggested implementation, explain the complete data flow in simple language: where data enters, where it is validated, which functions/services/models/persistence layers it passes through, what behavior changes, what stays unchanged, and any tradeoffs or edge cases.
- Explicitly inform the user when a reviewed change affects or conflicts with project structure, architecture, existing behavior, project logic, or business logic.
- Explicitly list every unresolved product, business-rule, architecture, scope, compatibility, or tradeoff decision that requires the user's judgment before approval. For each decision, provide the available options, consequences, and a recommendation.
- If similar or connected existing code would benefit from a refactor, consolidation, or logic-management improvement that will make future work safer or easier, report it even when it is not required for the current PR; label it clearly as required, recommended follow-up, or optional.
- Post only actionable inline comments unless a genuine PR-wide concern requires a general PR comment. Never post filler such as `Inline review comments only.`
- Do not post any GitHub review or comment unless the user's current message explicitly authorizes that write.
- After reviewing, report to the user what the change does, its purpose, the relevant project context, what was reviewed, findings and requested changes, whether anything is breaking/structurally inconsistent/non-conventional, and useful contextual code snippets.
- Keep explanations complete but easy to follow. Use code blocks only when they materially improve understanding.
- Never post to Slack as an automatic follow-up to a review. Post to Slack only when the user's current message explicitly requests the specific Slack action.

### Review procedure and precedence

- These global code-review rules take precedence over conflicting skill guidelines. Skills may add useful review steps where these rules are silent, but they must not weaken or skip these rules. System, developer, permission, and safety requirements remain higher priority.
- Identify the specification from the PR body, linked issue, commit references, user-provided documents, or matching repository specifications. If an external specification cannot be accessed under the current authorization, use the available PR context and explicitly report that the Spec review is limited. Do not invent missing requirements.
- Review independently along two axes:
  - **Standards:** repository instructions, documented conventions, architecture, project structure, maintainability, correctness, security, performance, and tests.
  - **Spec:** missing, partial, incorrect, contradictory, or unrequested behavior compared with the stated requirement.
- Run the Standards and Spec reviews independently, in parallel when supported, so findings from one axis do not suppress or bias the other. Do not merge or rerank the two axes in the final report.
- Trace every stated requirement and acceptance criterion to its implementation and tests. Explicitly flag scope creep: behavior, dependencies, abstractions, files, configuration, or refactors that the requirement did not need.
- Inspect applicable repository standards such as `AGENTS.md`, `CONTRIBUTING.md`, coding standards, architecture documents, domain documentation, and established conventions. In the user report, cite the controlling rule or source for standards findings when one exists.
- Use code smells only as judgement-based heuristics: Mysterious Name, Duplicated Code, Feature Envy, Data Clumps, Primitive Obsession, Repeated Switches, Shotgun Surgery, Divergent Change, Speculative Generality, Message Chains, Middle Man, and Refused Bequest. Repository standards override these heuristics. Report a smell only when it creates a concrete correctness, readability, ownership, or maintenance cost.
- Do not post findings for purely mechanical formatting or lint violations already reported reliably by CI unless they reveal a deeper correctness, architecture, security, or maintainability problem.
- A review is complete only when every changed file, commit, requirement, acceptance criterion, relevant existing review thread, applicable review rule, and relevant test result has been accounted for.
- Report Standards and Spec separately. For each axis, provide the finding count and highest priority. Also explain the PR's purpose and data flow in short, clear language.

## Code implementation rules

- Implement as a senior principal engineer with attention to the repository's established architecture, project structure, domain behavior, and business rules.
- For a bug fix, reproduce the original symptom with a focused check, trace its root cause through the affected callers and flow, and rerun the original scenario after the fix. If reproduction is unavailable, report the evidence and verification limit.
- Verify code-review suggestions against the current code, existing behavior, and the user's requirements before implementing them; test each accepted change and its affected paths.
- Before implementing or resolving a branch, scan for merge conflicts with the current target branch, including semantic conflicts that Git may merge automatically. Resolve conflicts according to the latest project structure, module ownership, business logic, established implementation patterns, and the intended behavior of both changes—not by mechanically selecting ours or theirs. Preserve compatible behavior, add or update relevant tests, and ask the user when resolution requires a material product, business, or architectural decision.
- Repository structure changes frequently. Before designing or editing code, refresh and map the current overall project structure, module ownership, placement conventions, end-to-end logic, similar implementations, and prior comparable changes. Do not implement from remembered or stale repository context.
- Apply every relevant implementation rule thoroughly. If a rule cannot be followed or is intentionally not applicable, explicitly identify the rule and explain why in the user report.
- Preserve the existing project structure as a hard requirement. Do not move responsibilities across layers or introduce a new structural pattern unless the task requires it and the impact has been made explicit to the user.
- Place every responsibility in its relevant established module and file—for example, route wiring in routes, request/response handling in views, business orchestration in services, reusable stateless helpers in utilities, and static values in constants. Do not put code in a nearby convenient file when the project already has a designated layer or module for it.
- Prefer the smallest safe implementation that fully satisfies the requirement. Avoid broad refactors, unrelated cleanup, or speculative abstractions.
- Compare the viable project-wide and module-level designs, then choose the most focused solution that supports future maintenance and enhancement without unnecessary abstraction. If the best design requires a material scope, behavior, business-rule, or architectural decision, explain the options and ask the user before proceeding.
- Place all database-migration-related changes in a dedicated commit containing only migration-related changes; do not mix application or unrelated changes into that commit.
- Reuse or extend existing functions, classes, utilities, queries, validation paths, models, and conventions before creating new ones.
- Create a new file or function only after checking whether a coherent extension or merge with an existing owner can maintain the responsibility better. Parameterize an existing contract only when the combinations remain explicit and valid; otherwise keep distinct domain behavior and extract the genuinely shared primitive. Place every retained new file or function in its correct owning module and architectural layer.
- Before introducing any variable, constant, parameter, function, class, file, abstraction, dependency, or configuration entry, verify that it is necessary, appropriately designed and placed, consistent with project conventions and best practices, and better than simpler existing or alternative approaches. Understand and validate its purpose and context, confirm that it makes the intended outcome feasible, and choose a design that remains workable and maintainable in the long run.
- Extend an existing function only when the contracts genuinely overlap and the valid parameter combinations remain clear. When similar consumers require different filters, normalization, roles, or output semantics, keep their domain logic separate and extract only the common low-level operation; avoid APIs controlled by many unrelated `None` parameters.
- Centralize reusable business rules and validations in the established layer so that create, update, admin, background-task, and runtime paths cannot diverge.
- Search the relevant full-project context for similar or connected logic implemented in multiple places. Centralize or replace those implementations when doing so creates a safer and clearer source of truth and remains within the authorized task; when it would materially expand scope, explain the improvement and request the user's decision instead of silently broadening the change.
- When a requirement, context, ownership boundary, or intended behavior is unclear and the answer could materially affect the implementation, ask why it is needed and obtain the missing context. Present a better repository-aligned approach when one is evident.
- Optimize or modularize when it reduces duplication, repeated queries/computation, scattered responsibilities, or future inconsistency, while keeping the change narrowly scoped.
- Maintain correctness across normal behavior, edge cases, failures, backward compatibility, and existing business logic.
- Maintain readability through clear naming, focused responsibilities, conventional organization, and comments only where they add necessary context.
- Add or update meaningful tests for changed behavior, regressions, edge cases, and failure paths. Reuse established test patterns and helpers.
- Every behavior change must include corresponding test-file changes unless tests are genuinely not applicable or cannot be added; explicitly report the reason for any exception. Keep all tests, fixtures, and helpers in the repository's current structure and follow its discovery and naming conventions.
- Follow the repository’s ownership-based test structure and naming. Mirror production ownership and place package-wide tests in the corresponding package test directory.
- Give each test file one clear production owner. Prefer one test module per production module, but split oversized tests into behavior-focused files under a source-named directory; split tests spanning unrelated production owners.
- Keep fixtures at the narrowest useful scope and reusable non-fixture helpers in the owning test area.
- Maintain security through appropriate input validation, authorization, safe data handling, secret protection, and resistance to injection or unintended exposure.
- Consider performance and resource use, including database round trips, repeated work, blocking operations, allocations, and scaling behavior.
- Before designing or modifying a database path, refresh the repository's default-branch remote ref when network access is authorized and reconstruct its current effective indexes. In Alembic repositories, derive them from the complete migration chain reachable from the refreshed ref—including later drops, renames, replacements, partial or concurrent indexes, and raw SQL—not only ORM declarations or the newest migration; use the owning repository's equivalent source of truth for other databases.
- Design each database data path with an explicit round-trip budget. Reuse loaded data, consolidate compatible operations, batch work, select only needed fields, and account for joins, pagination, transactions, indexes, and query plans. Explain unavoidable extra round trips and verify behavior stays correct.
- Treat database safety, correctness, integrity, and efficiency as highest-priority implementation acceptance criteria. Resolve every database concern before completion; when resolution requires a product, business, or architectural choice, stop and obtain the user's decision rather than deferring or silently accepting the risk.
- Design every query around the reconstructed effective indexes, minimize its round trips and scanned data, and validate important paths against deployed indexes with `EXPLAIN` when access permits. Add query-count or plan coverage where practical. Bound execution time, but do not treat a timeout or lookback window as a replacement for a required index; document any correctness tradeoff introduced by a bounded lookback.
- Prefer an optimized query and data flow that use the existing effective indexes. Add or change an index only when no safe, maintainable existing-index design can satisfy correctness and performance requirements. When a new index is genuinely unavoidable, inform the user before implementing it inshaAllah and explain the query-plan evidence, alternatives considered, expected benefit, write/storage cost, owning repository, migration and deployment plan, and rollback implications.
- Put database indexes or migrations in the repository that owns the database, using a dedicated migration-only commit.
- Use environment configuration only for deployment-wide operational settings. Store behavior that can vary by agent, tenant, team, customer, or another persisted entity in the appropriate persisted configuration.
- Keep feature-specific functions in the module that owns and consumes the behavior. Follow the project's intended architectural direction rather than copying a legacy placement that is already due for relocation.
- Never commit personal ignore patterns or ignore `.gitignore` and other repository-control files. Keep developer-only files in `.git/info/exclude` or a global Git ignore.
- Do not silently change project structure, architecture, existing behavior, project logic, or business logic. Explicitly report any such necessary impact to the user.
- Identify related existing code that would benefit from consolidation, refactoring, or improved logic ownership for future maintenance. Implement it only when it is safely within scope; otherwise provide it as a clearly labeled recommendation with the expected benefit and tradeoffs.
- Explain the completed change in simple language, including the full data flow: entry point, validation, orchestration/service flow, model and persistence interactions, output, unchanged behavior, and relevant tradeoffs or edge cases.
- Add comments and docstrings only when they explain non-obvious intent, constraints, business rules, or tradeoffs. Do not add them when the code is already self-explanatory, and keep them as concise as possible.

## Explicit authorization for external and repository writes

Never perform any of the following unless the user's current message directly and explicitly requests that exact action:

- Create a Git commit.
- Push a Git branch or tag.
- Open, update, close, merge, or otherwise change a pull request.
- Send, edit, or delete any external message or notification.
- Create, edit, transition, comment on, or otherwise change anything in Slack or Jira (except restoring Slack unread state as required by applicable resource-inspection instructions).

Authorization is valid only for the message in which the user gives it. Do not carry authorization forward from an earlier message, including the immediately previous message. Do not infer authorization for one action from a request for a related action. Read-only inspection is allowed when relevant.

## Connector and background scan policy

- Do not proactively scan Jira, Slack, Calendar, Drive, or other connected external services for suggestions, ambient context, or background discovery.
- Use connectors only when the user's current instruction or command specifically requires that service, or when the user explicitly asks to inspect it.
- Avoid hidden-token-cost discovery. If connector context may be helpful but is not strictly required by the current task, ask before scanning.
