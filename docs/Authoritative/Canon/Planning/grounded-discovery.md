---
id: craig-architecture-docs-authoritative-canon-planning-grounded-discovery
title: Objective-to-Surface Discovery
summary: Explains relevant searches, inspection of actual owners and behavior, exclusions,
  confidence, and changing evidence.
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
- architecture-assessment.md
- ../Architecture/LocalContracts/scope-and-discovery.md
- ../AgenticDevelopment/bindings-and-materialization.md
- ../../../../templates/architecture-discovery.md
supersedes: []
---

# Objective-to-Surface Discovery

## Purpose

Ground proposed work in the system that exists rather than infer its design from the objective alone.

## Scope

Practical explanation of bounded work, ownership, deliberate evolution, local contracts, and meaningful verification under the approved core. The [core](../../Identity/core-profile-obligations.md) owns minimum obligations; this guide adds no universal planning schema or work hierarchy.

## Binding Decisions

### Derive the search from the outcome

Restate the objective using domain nouns/verbs, user-visible terminology, likely synonyms, and relevant runtime/provider terms. Identify plausible owners and boundaries. Search the governing guide/contract route, then actual implementation, consumers, configuration, tests/fixtures, and generated/runtime inputs that plausibly affect that outcome. Use the project's actual indexes and tools; a portable standard does not depend on one search command or directory layout.

Search results are leads. Open the relevant artifacts, inspect definitions and consumers, and trace representative allowed, rejected, and failed paths. A familiar filename, matching symbol, or matching test name is not evidence that it owns the required behavior. In a new project, verify the absence of an existing owner in the inspected scope and state the assumptions that justify a new one.

| Surface | Questions to resolve |
| --- | --- |
| Requirements and local contracts | Which rule/owner governs? What public behavior, dependencies, gaps, and checks apply? |
| Code and consumers | Where is the rule implemented and called? What data/state and error meaning cross the boundary? |
| Configuration/composition | What selects actual adapters, feature paths, environment behavior, or capabilities? |
| Tests/fixtures | Which relevant cases are covered? What do mocks omit? What invariant or failure path is unproved? |
| Generated/materialized surfaces | Which source/template/manifest owns durable meaning? Is the output current and actually consumed? |
| Existing plans and assignments | Is the work already assigned, deferred, superseded, or dependent on another change? |

Inspect only applicable families. Explain a meaningful exclusion, such as “storage schema excluded because the existing state and repository operation already represent this transition.” Do not fill every category with a token file to make a table look complete.

### Record a useful finding

Connect a surface to an observation and its consequence for the plan: “The existing cancellation policy rejects collected reservations; the application use case can expose it through the current repository contract, so another status store is unnecessary.” Include relevant path/symbol or durable reference and the state inspected when later change would make the observation ambiguous.

“Inspected backend and frontend; architecture looks fine” supplies no owner, behavior path, reason for scope, or change conclusion. A compact finding can still be sufficient; volume is not proof.

### Judge sufficiency and revisit material changes

State whether the inspected scope supports the next decision, which uncertainty remains, and why it matters. Distinguish facts observed in artifacts, inferences about their behavior, actual executed checks, and unknown live conditions. If a required owner, contract, relevant consumer, or evidence path remains unresolved, identify a bounded next investigation or eligible decision rather than invent a confident task.

At worker intake and after material prerequisite changes, compare the plan with current truth. A moved owner, changed public contract, stale fixture, or new target state can invalidate the intended split. Refresh the affected findings; do not repeat the entire repository study when the unchanged context is still sufficient.

## Constraints

Apply actual assignment and project governance. Planning records do not override requirements owners or grant consequential operations. Preserve existing authorization for routine compatible work; unresolved decisions hold their dependent work.

## Non-Goals

No required project-management tool, fixed artifact ladder, agent roster, branch scheme, or runtime framework.

## Related Artifacts

- [Assessment](architecture-assessment.md)
- [Contract discovery](../Architecture/LocalContracts/scope-and-discovery.md)
- [Runtime ownership](../AgenticDevelopment/bindings-and-materialization.md)
- [Discovery aid](../../../../templates/architecture-discovery.md)
