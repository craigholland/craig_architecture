---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-capacity-and-coordination
title: Capacity, Parallel Work, and Integration
summary: Explains planning capacity, actual availability, safe decomposition, and
  assembled accountability.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- agentic-development
- core-guidance
related:
- composition-and-capabilities.md
- workflows.md
- contributor-authority.md
- ../../../../examples/bounded-delegation-and-return.md
supersedes: []
---

# Capacity, Parallel Work, and Integration

## Purpose

Use available capability without creating dependent parallel work or losing integration ownership.

## Scope

Planning and coordination choices when multiple work streams are considered. The current task/host governs whether additional actors may be used.

## Binding Decisions

### Separate three kinds of truth

| Information | Useful for | Does not establish |
| --- | --- | --- |
| Governed planning assumptions | Shaping feasible independent work and reserves; identifying specialized capability needs. | Current worker availability or assignment. |
| Live runtime observation | What actors/tools are presently reachable or occupied. | Authority to start work or change the planning policy. |
| Assignment/claim/ownership record | Who has accepted what bounded responsibility under which authority. | Capacity for unrelated work, or successful completion. |

When a project uses a capacity artifact, name its owner, reviewed assumptions, total/reserved/usable capacity, relevant eligibility/specialization, and update route. A simple note may be sufficient. Static shape/coherence checks cannot prove real availability. Surface materially stale assumptions rather than silently rewriting them from ambient runtime state.

### Test independence before parallelizing

Identify blocking base work first: shared contract, migration, architecture decision, common fixture, or prerequisite environment. Spare capacity does not remove these dependencies. Split work only where inputs and ownership permit useful independent progress; protect shared surfaces or sequence their edits. A coherent integration owner and relevant assembled checks remain necessary.

Account for constrained capabilities, reserved review/operations work, integration effort, and current limits. A nominal worker count is a ceiling for considered work rather than a throughput target. Unknown availability remains unknown; use a conservative sequential path or refresh the assumption through its owner.

### Coordinate outcomes, not labels

An assigned coordinator can track known assignments, dependencies, actual evidence, missing inputs, and next decisions. Observation, reminders, gate checks, and repository actions each need appropriate scope. A heartbeat is a liveness observation, not proof of useful progress or current acceptance; silence is not approval. A coordinator's readiness recommendation is distinct from independent review and reserved approval.

At assembly, inspect contract compatibility, conflicting assumptions/edits, duplicate abstractions, and cross-boundary behavior. Verify the integrated state rather than merely concatenate delegate reports. Preserve each result's scope and identify new deltas or unverified portions.

For example, two parallel UI/API implementations need an agreed API contract first. A frontend specialist that cannot render the UI cannot satisfy a rendered-evidence expectation by assertion. Queue, lease, retry, scheduling, and heartbeat enforcement are additional system choices, not outcomes proved by a capacity note.

## Constraints

No task author may silently expand delegation rights, assign an unavailable actor, or turn a capacity estimate into a policy. Applicable project concurrency limits still govern.

## Non-Goals

No required capacity file/schema, fixed number of runtimes, scheduling service, automatic fan-out, or universal branch strategy.

## Related Artifacts

- [Composition](composition-and-capabilities.md)
- [Workflow recipes](workflows.md)
- [Authority](contributor-authority.md)
- [Delegated example](../../../../examples/bounded-delegation-and-return.md)
