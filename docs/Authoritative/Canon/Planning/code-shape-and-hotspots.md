---
id: craig-architecture-docs-authoritative-canon-planning-code-shape-and-hotspots
title: Code Shape and Planning Hotspots
summary: Explains duplicate creation, shared edits, folder cohesion, file reviewability,
  and missing-concept signals.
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
- ../Architecture/design-principles.md
- ../Architecture/evolution-and-reviewability.md
- decomposition-and-sequencing.md
- ../Architecture/LocalContracts/scope-and-discovery.md
supersedes: []
---

# Code Shape and Planning Hotspots

## Purpose

Expose structural risk while the plan can still change cheaply.

## Scope

Practical explanation of bounded work, ownership, deliberate evolution, local contracts, and meaningful verification under the approved core. The [core](../../Identity/core-profile-obligations.md) owns minimum obligations; this guide adds no universal planning schema or work hierarchy.

## Binding Decisions

### Review the expected change map

List planned creations, modifications, moves, generated outputs, and affected consumers at the useful level of detail. A file map may be approximate until discovery is sufficient; label uncertainty. Compare sibling work and existing assignments before assigning separate writers.

| Signal | Investigation / useful response |
| --- | --- |
| Two tasks create the same public file or concept | Find the actual owner; establish one creation/base and explicit downstream extensions. |
| Many tasks converge on one file | Examine common responsibility, shared interface, edit ownership, sequencing, and earlier integration. |
| Broad folder requires a vague or exception-filled contract | Check whether several bounded concerns need clearer homes or a coherent parent/child contract structure. |
| Growing file is hard to review in one focused pass | Identify unrelated responsibilities and behavioral seams before adding another section. |
| Chains of helpers obscure policy/state | Trace repeated concept, invariant, lifecycle, and consumers; consider a focused policy, value, object, or module where it expresses real meaning. |
| New layer/interface has no consumer or repeats an existing owner | Reuse/repair the existing boundary or justify the new seam with concrete behavior and dependencies. |
| Tests/contracts postponed until every child is “done” | Attach relevant checks/reconciliation to behavioral work and name assembled integration responsibility. |

Pure helpers and colocated exploratory code can be useful. Counts, nesting, line length, file size, and folder depth are signals for inspection, not proof of an architectural defect. A focused function may express a rule well; an object is useful when it names real responsibility, identity, state, or invariants rather than moving the same sprawl behind a class.

### Preserve the architectural reason

Propose a bounded refactoring only when it supports the assigned outcome or has its own authority. Identify which callers/contracts change, what behavior stays true, how composition/dependencies remain correct, and what proof the move needs. Under exploration, retain a migration path and preserve inward dependencies; architectural maturity is separate from runtime mode.

### Record the decision, not a cosmetic score

Explain the meaningful hotspot and response in the assessment/task: reuse the existing owner, establish a shared base, sequence writers, split a concern, narrow an assignment, or intentionally retain a cohesive file. If the finding changes the plan, update affected dependencies and consumer checks. A smaller diff or deeper folder tree alone is not an improvement.

## Constraints

Apply actual assignment and project governance. Planning records do not override requirements owners or grant consequential operations. Preserve existing authorization for routine compatible work; unresolved decisions hold their dependent work.

## Non-Goals

No required project-management tool, fixed artifact ladder, agent roster, branch scheme, or runtime framework.

## Related Artifacts

- [Design owner](../Architecture/design-principles.md)
- [Evolution owner](../Architecture/evolution-and-reviewability.md)
- [Decomposition](decomposition-and-sequencing.md)
- [Contract scope](../Architecture/LocalContracts/scope-and-discovery.md)
