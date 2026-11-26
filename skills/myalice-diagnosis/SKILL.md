---
name: myalice-diagnosis
description: Diagnose a Myalice bug, incident, regression, production mismatch, failing test, or performance problem. Use when the user asks why something is broken, slow, inconsistent, or behaving differently; remain read-only unless the user also requests a fix.
---

# Myalice diagnosis

Read `../myalice-engineering/SKILL.md` completely and apply it, then read these
authoritative references completely:

- `../myalice-engineering/references/global-engineering-rules.md`
- `../myalice-engineering/references/myalice-workspace-rules.md`
- [Myalice database access](../myalice-database-access/SKILL.md), using the
  local authority identified in the workspace rules when available. Load it at
  diagnosis start. Apply its tunnel and target checks if live database evidence
  is needed, even when the database client is already open.

## Workflow

1. Define the observed symptom, expected behavior, environment, time window, and
   stable identifiers. Separate confirmed facts from assumptions.
2. Trace the end-to-end path across clients, APIs, services, tasks, persistence,
   providers, and delivery. Include unchanged shared helpers reached by the
   failing path.
3. Reproduce locally or in a safe focused harness when possible. If not, use the
   narrowest authorized runtime evidence: correlated logs, traces, read-only
   configuration, bounded database reads, deployed versions, and source history.
   Minimize the reproduction and control time, randomness, state, and concurrency
   where relevant. Compare a working path with the failing path, including
   deployment, inputs, configuration, and boundary payload differences.
4. When the cause is ambiguous, rank plausible hypotheses by evidence and choose
   the smallest falsifiable check that separates them. Change one relevant
   variable at a time; record what each result rules in or out. Prefer primary
   evidence over names, comments, or a single downstream error.
5. Continue from symptom to root cause. Check sibling callers and modes so the
   apparent fix point does not leave the same defect elsewhere. Repeated failed
   attempts require reassessing the hypothesis, assumptions, and architecture;
   they do not by themselves prove the architecture is wrong.
6. Stop at diagnosis unless implementation was explicitly requested. Do not
   mutate production, staging, repositories, tickets, or messages while
   gathering evidence.

Use events or bounded condition polling for asynchronous observations instead
of arbitrary sleeps, unless elapsed time is itself the behavior under test.
Remove temporary instrumentation from an authorized harness after diagnosis;
do not add instrumentation to live systems without separate authorization.

## Completion

Report the root cause and confidence, evidence chain, affected and unaffected
paths, reproduction or verification result, limitations, and the smallest safe
fix location. Clearly label an unconfirmed hypothesis and the next discriminating
check instead of presenting it as fact.
