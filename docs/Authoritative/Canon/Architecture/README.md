---
id: craig-architecture-architecture-navigation
title: Architecture Guidance
summary: Routes architectural decisions to focused guidance, local contracts, and
  self-contained worked examples.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- architecture
- navigation
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- ../../../README.md
- components-and-contracts.md
- ../../../../examples/component-contract-map.md
- ../DomainModeling/README.md
- ../Persistence/README.md
- ../IdentityAndAuthority/README.md
- LocalContracts/README.md
- ../Planning/README.md
supersedes: []
---

# Architecture Guidance

## Purpose

Find the rule owner and the smallest boundary that makes a change safe to build, substitute, and verify.

## Scope

Language-agnostic architecture guidance explaining the approved [core obligations](../../Identity/core-profile-obligations.md). That decision owns minimum adopter requirements. Topic guides explain their application; examples bind their own illustrative domains.

## Binding Decisions

### Read by decision

| Decision | Guide | Useful outcome |
| --- | --- | --- |
| Identify stable meaning and ownership | [Principles](principles.md) | Locate the rule owner and authoritative state. |
| Evaluate cohesion, contracts, and variation | [Design principles](design-principles.md) | Choose a useful seam without introducing unused abstractions. |
| Add an external capability or change wiring | [Boundaries and composition](boundaries-and-composition.md) | Preserve inward source dependencies and translate external shapes. |
| Split responsibilities or map a system | [Components and contracts](components-and-contracts.md) | Identify public ownership, consumers, and actual integration assumptions. |
| Choose concept, participation, history, or work models | [Domain-modeling routes](../DomainModeling/README.md) | Apply relevant semantics without importing a uniform model hierarchy. |
| Choose storage, consistency, publication, or recovery semantics | [Persistence routes](../Persistence/README.md) | Bind guarantees to actual state/effect boundaries and evidence. |
| Make a state change reproducible | [Behavior and state](behavior-and-state.md) | Expose inputs, valid transitions, failures, and external effects. |
| Evolve a prototype or decompose a change | [Evolution and reviewability](evolution-and-reviewability.md), [grounded planning routes](../Planning/README.md) | Keep provisional work movable, discover actual owners, and assess the assembled outcome. |
| Decide identity, contextual permission, or accountability | [Authority routes](../IdentityAndAuthority/README.md) | Find actor, operation/target, evidence, governing owner, and proof limits. |
| Reconcile nearby guidance | [Local-contract routes](LocalContracts/README.md) | Find scope, reconcile rules/facts, and interpret actual verification without boilerplate. |

For a small change that adds storage, read [the reservation seam](boundaries-and-composition.md#an-illustrative-boundary) first: who owns the interval rule, what the application needs from storage, and which code depends on which contract. If the change also needs an exclusive booking guarantee, follow the [worked booking map](../../../../examples/component-contract-map.md) for the revision and failure boundary. Use the [map aid](../../../../templates/component-contract-map.md) or [multi-boundary walkthrough](../../../../examples/multi-boundary-change.md) when several owners must change.

### Apply only the relevant detail

Start with the relevant row and the affected project's contracts and code. For work under a core binding, resolve applicable obligations with their existing owner; a short route does not waive them. Read across components when the operation crosses owners or depends on their guarantees, not just because the index links to them.

### Keep disciplines distinct

Architecture describes ownership, behavior, dependencies, and evolution. Domain modeling develops the project's concepts and relationships. Persistence implements chosen state and consistency semantics. Agentic development governs contributors and runtime workflows. Verification supplies evidence, and repository operations govern consequential delivery actions. Read their applicable guidance as those areas are built out; architecture does not silently assume their unapproved prescriptions.

## Constraints

This guide stands on its own terms and local definitions. The approved core and approval policy govern interpretation. Diagrams identify source dependencies separately from runtime calls. Logical components and deployment units remain separate choices.

## Non-Goals

This index does not prescribe a package tree, a deployment architecture, or a uniform domain hierarchy, and does not claim that the entire initial release is complete.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [All task routes](../../../README.md)
- [Components and contracts](components-and-contracts.md)
- [Worked example](../../../../examples/component-contract-map.md)
- [Domain-modeling routes](../DomainModeling/README.md)
- [Persistence routes](../Persistence/README.md)
- [Authority routes](../IdentityAndAuthority/README.md)
