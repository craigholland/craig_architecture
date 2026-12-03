---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-composition-and-capabilities
title: Agent Composition and Reusable Capabilities
summary: Explains direct skills, bounded specialists, and responsibility boundaries
  with proportionate composition.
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
- glossary.md
- contributor-authority.md
- role-and-specialist-catalog.md
- capability-catalog.md
- capacity-and-coordination.md
supersedes: []
---

# Agent Composition and Reusable Capabilities

## Purpose

Keep the assembled outcome accountable while using only the capabilities and separation that help the work.

## Scope

Composition choices under an actual assignment. The [authority owner](contributor-authority.md) governs whether delegation and particular operations are permitted.

## Binding Decisions

### Choose the smallest useful arrangement

Start with an accountable contributor who can perform the task directly. Attach or consult a reusable skill when a technique repeats. Consider a specialist when an authorized separate assignment has a stable narrow scope, curated capabilities, useful isolation, and a clear return. Separate actors can help bound context or obtain a fresh perspective; additional labels alone do neither.

| Observation | Useful response |
| --- | --- |
| One contributor can complete a coherent change | Direct work with relevant skills and checks. |
| A procedure repeats across responsibilities | A reusable skill with a bounded contract. |
| A narrow repeatable bundle benefits from separate execution | An optional specialist with bounded intake/return. |
| Work repeatedly needs product judgment, integration, or cross-boundary decisions | Keep those decisions with the accountable owner; revisit the split rather than granting the delegate ambient authority. |
| “Review specialist” is the original producer with another label | Describe self-review honestly; appointing an independent reviewer is a separate authority decision. |

The parent may do some work directly and delegate other parts. It integrates results, checks conflicting assumptions, reconciles contracts, and assesses assembled acceptance. A delegate's successful local check is evidence about its scope, not proof of the combined result.

### Describe a capability well enough to apply

A useful skill definition supplies purpose, knowledge/ecosystem scope, inputs/preconditions, decision heuristics, working method, bounded outputs, verification expectations, constraints, and escalation conditions. Common role/mode affinities help discovery but do not confer ownership. State relevant version or environment assumptions when behavior depends on them.

For example, interface authoring consumes an approved flow and API contract, selects state/component boundaries, handles loading/empty/error interactions, and returns a focused change with appropriate rendered evidence. It does not decide pricing, privacy policy, backend domain truth, or deployment authority. [The capability catalog](capability-catalog.md) provides additional selectable definitions.

### Keep discovery deliberate

Find the concepts needed for the task first: authority owner, affected contracts, workflow, relevant capability, binding, and actual implementation/checks. Then resolve them through the project's entry route, index, explicit references, manifest, or documented layout. Required inputs and optional conveniences should be distinguishable. A platform's familiar directory name is insufficient evidence that it owns the work.

One actor may perform planning, implementation, documentation, and self-review in sequence. Keep those responsibilities visible where useful without inventing separate runtime actors. If a project requires independence, an eligible distinct review assignment and its actual execution are needed.

## Constraints

Host instructions and the assignment determine actual tool/skill use and delegation. Do not load every catalog entry, invoke unneeded tools, or create extra actors to match this conceptual model.

## Non-Goals

No mandatory role files, specialist roster, registration service, model selection policy, or concurrency count.

## Related Artifacts

- [Vocabulary](glossary.md)
- [Authority](contributor-authority.md)
- [Patterns](role-and-specialist-catalog.md)
- [Capabilities](capability-catalog.md)
- [Capacity](capacity-and-coordination.md)
