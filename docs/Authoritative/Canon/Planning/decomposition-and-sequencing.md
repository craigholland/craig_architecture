---
id: craig-architecture-docs-authoritative-canon-planning-decomposition-and-sequencing
title: Coherent Decomposition and Dependency-Aware Sequencing
summary: Explains work meaning, blocking bases, capacity, integration, scale signals,
  and deliberate reslicing.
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
- planning
- core-guidance
related:
- ../AgenticDevelopment/capacity-and-coordination.md
- ../Architecture/evolution-and-reviewability.md
- code-shape-and-hotspots.md
- task-contracts-and-intake.md
- assembled-review-and-handoff.md
supersedes: []
---

# Coherent Decomposition and Dependency-Aware Sequencing

## Purpose

Split work so each contribution is understandable and its assembled outcome remains accountable.

## Scope

Practical explanation of bounded work, ownership, deliberate evolution, local contracts, and meaningful verification under the approved core. The [core](../../Identity/core-profile-obligations.md) owns minimum obligations; this guide adds no universal planning schema or work hierarchy.

## Binding Decisions

### Choose levels for meaning

Projects may use milestone/release, epic, story, task, and reviewable delivery unit names. Common meanings are an outcome/package, a coherent capability/module, an executable objective, and a concrete change surface. Local terminology and which levels exist are project choices. One small task can express a complete change; do not create empty parents to match a diagram.

Carry outcome, governing constraints, acceptance, unresolved decisions, and integration responsibility down the selected levels. A child that preserves its own file scope can still fail the parent objective. Explain why the split follows meaningful ownership, behavior, dependencies, or review boundaries rather than ticket count alone.

### Sequence what must be shared first

Identify blocking work: an unresolved policy decision, shared API/schema, state transition, migration, public export, environment, or common fixture. Establish the needed contract before consumers develop incompatible assumptions. Some useful discovery may proceed while implementation waits; distinguish that from claiming the dependency is already satisfied.

| Plan element | Make explicit |
| --- | --- |
| Bounded item | Outcome, owned surfaces, non-goals, acceptance, verification, and return target. |
| Dependency | Required result and readiness evidence; do not rely only on item order or a “done” label. |
| Parallel lane | Why it can proceed independently, capability/availability assumptions, and shared-edit conflict handling. |
| Recomposition | Who assembles the results, in what order, against which public contracts and accepted/rejected cases. |
| Parent acceptance | Which assembled scope is assessed and who may accept it; child evidence is an input. |

Use [capacity guidance](../AgenticDevelopment/capacity-and-coordination.md) where parallel work is considered. Include the accountable contributor and review/integration demands in usable capacity. A governed snapshot is distinct from live availability and actual assignment. A sequential path is valid when authorization, capability, or availability favors it.

### Keep boundaries coherent

A small change may touch a bounded set of application, adapter, UI, tests, and contract surfaces under one accountable assignment. Split when responsibility, integration risk, independent review, competing edit scope, or cognitive load makes that useful. If a project explicitly selects a single-lane policy, bind it locally and name the parent integration owner. A universal rule to create one task per file, layer, or technology would obscure some coherent outcomes.

Map expected new and modified surfaces before parallelizing. Repeated creation of the same file, many writers to a shared hotspot, or tests deferred to an ownerless final task are warnings. Pull integration earlier when the shared contract or execution path is uncertain. Include required verification, documentation, and contract reconciliation in the work that changes the behavior.

### Use size as a prompt for judgment

Possible starting heuristics are a review surface around 500 changed code lines, a task around five initial implementation slices, a capability/story around ten tasks, or an outcome/epic around five stories. They are optional investigation prompts, not limits, minimums, or evidence of quality. Generated content, mechanical changes, documentation, bootstrap work, and tightly coupled behavior need context; a much smaller diff can still be unsafe or incoherent.

Ask whether the reviewer can understand behavior, boundaries, risks, and proof in a focused pass. Many corrective follow-ups can indicate missing discovery or acceptance, not merely a need to recalculate counts. Re-slice when actual findings change the work; preserve completed evidence, assess downstream impact, and route any scope/authority change appropriately.

## Constraints

Apply actual assignment and project governance. Planning records do not override requirements owners or grant consequential operations. Preserve existing authorization for routine compatible work; unresolved decisions hold their dependent work.

## Non-Goals

No required project-management tool, fixed artifact ladder, agent roster, branch scheme, or runtime framework.

## Related Artifacts

- [Capacity owner](../AgenticDevelopment/capacity-and-coordination.md)
- [Reviewability](../Architecture/evolution-and-reviewability.md)
- [Shape assessment](code-shape-and-hotspots.md)
- [Task contract](task-contracts-and-intake.md)
- [Assembled handoff](assembled-review-and-handoff.md)
