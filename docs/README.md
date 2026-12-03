---
id: craig-architecture-documentation-navigation
title: Documentation Navigation
summary: Provides short task routes through the independent guide and separates adoption
  from repository maintenance.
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
- navigation
- task-routes
- adoption
- buildout
related:
- ../README.md
- Authoritative/Identity/core-profile-obligations.md
- Authoritative/Canon/Ontology/Documentation-Ontology.md
- ../tools/README.md
- Authoritative/Canon/Architecture/README.md
- ../examples/component-contract-map.md
- Authoritative/Canon/DomainModeling/README.md
- ../templates/domain-model-decision.md
- Authoritative/Canon/Persistence/README.md
- Authoritative/Canon/IdentityAndAuthority/README.md
- Authoritative/Canon/Architecture/LocalContracts/README.md
- Authoritative/Canon/AgenticDevelopment/README.md
- Authoritative/Canon/Planning/README.md
- Authoritative/Canon/Verification/README.md
- Authoritative/Canon/CI/README.md
- Authoritative/Canon/RepoManagement/README.md
- Authoritative/Canon/Supplements/README.md
- Authoritative/Canon/Adoption/README.md
- Authoritative/Canon/DomainModeling/semantic-type-ownership.md
- Authoritative/Canon/Persistence/record-identity-standard.md
- Authoritative/Canon/Supplements/Python/implementation-standard.md
supersedes: []
---

# Documentation Navigation

## Purpose

Help readers find applicable requirements and a next action without reading the entire collection for each task.

## Scope

The supplied collection includes focused architectural, modeling, persistence, authority, local-contract, agentic, planning, verification, repository and selected technology guidance, with practical aids and self-contained examples. Use the matching task route and actual project owners.

The core selection and compatibility policy are approved. The collection release is unassigned; bind an immutable snapshot and state actual applicability, gaps and evidence. Optional language/runtime fixtures and diagnostic checkers retain their own tested scope and proof limits.

## Binding Decisions

### Choose a task route

| Task | Read in order | Result |
| --- | --- | --- |
| Understand architecture | [Principles](Authoritative/Canon/Architecture/principles.md), [boundaries](Authoritative/Canon/Architecture/boundaries-and-composition.md), [evolution](Authoritative/Canon/Architecture/evolution-and-reviewability.md). | Understand ownership, dependencies, behavior, and proportionate structure. |
| Choose detailed architecture guidance | [Architecture decision routes](Authoritative/Canon/Architecture/README.md). | Read only the topics needed for the change. |
| Map components or a shared capability | [Components and contracts](Authoritative/Canon/Architecture/components-and-contracts.md), [map aid](../templates/component-contract-map.md), [worked map](../examples/component-contract-map.md). | Trace meaning, public contracts, source dependencies, and actual implementation. |
| Choose or change a domain model | [Domain decision routes](Authoritative/Canon/DomainModeling/README.md), affected project contract, [decision aid](../templates/domain-model-decision.md) if useful. | Select only applicable patterns and explain meaning, alternatives, and evidence. |
| Examine state or external effects | [Persistence decision routes](Authoritative/Canon/Persistence/README.md), relevant topic, applicable project contract. | Explain ownership, storage, consistency, history, publication, and recovery guarantees actually promised. |
| Place native types or select implementation conventions | [Semantic type ownership](Authoritative/Canon/DomainModeling/semantic-type-ownership.md), [selected Python standard](Authoritative/Canon/Supplements/Python/implementation-standard.md), [selectable record identity](Authoritative/Canon/Persistence/record-identity-standard.md) when relevant. | Distinguish semantic ownership from transport/ORM/private state and record the actual selected engineering scope without extending the core. |
| Decide who may act or explain an action | [Identity/authority routes](Authoritative/Canon/IdentityAndAuthority/README.md), applicable policy owner and project contract. | Distinguish identity, acting context, evidence, target scope, freshness, and accountability. |
| Perform or organize agent work | [Agentic task routes](Authoritative/Canon/AgenticDevelopment/README.md), [authority owner](Authoritative/Canon/AgenticDevelopment/contributor-authority.md), affected local contract. | Choose direct work, optional authorized delegation, useful records, and honest return/integration. |
| Discover, plan, or intake a change | [Planning task routes](Authoritative/Canon/Planning/README.md), relevant architecture/contract owner, [task aid](../templates/bounded-task-plan.md) when useful. | Ground the objective in actual surfaces, choose bounded work and evidence, and preserve authority through handoff. |
| Verify or review a change | [Verification routes](Authoritative/Canon/Verification/README.md), relevant contract, [CI routes](Authoritative/Canon/CI/README.md) for selected profiles. | Meaningful checks, inspected evidence, actual independence and honest freshness/gaps. |
| Perform a repository operation | [Operation routes](Authoritative/Canon/RepoManagement/README.md), actual project binding and authorization. | Identify operation/target/principal, relevant conditions and actual result. |
| Apply a selected technology | [Supplement routes](Authoritative/Canon/Supplements/README.md), actual stack/project contract. | Use bounded mechanisms and tested example scope without redefining the core. |
| Establish adoption scope or upgrade | [Adoption routes](Authoritative/Canon/Adoption/README.md), applicable guide and aid. | Immutable binding, requirement resolution, choices, applicability, honest gaps and deliberate upgrades. Active profile and approved compatibility policy; collection release remains unassigned. |
| Change a component/capability | Its local contract, [boundaries](Authoritative/Canon/Architecture/boundaries-and-composition.md), [evolution](Authoritative/Canon/Architecture/evolution-and-reviewability.md). | Find ownership, preserve dependencies, and choose meaningful checks. |
| Create/reconcile a contract | [Contract task routes](Authoritative/Canon/Architecture/LocalContracts/README.md), applicable guide/aid, nearest binding. | Discover coherent scope; reconcile current truth; preserve rules; verify actual inputs and limits. |
| Make a cross-boundary change | [Change walkthrough](../examples/multi-boundary-change.md), affected project owners and contracts. | Reconcile the assembled behavior and evidence without importing an example's model wholesale. |
| Interpret/author a document | [Ontology](Authoritative/Canon/Ontology/Documentation-Ontology.md), [composition](Authoritative/Canon/Ontology/README.md), topic owner. | Choose class, template, and safe-use boundary. |

### Interpret class before acting

| Class | Safe use |
| --- | --- |
| `authoritative` | Binding truth within scope and actual approval. |
| `planning` | Intended work consistent with authority. |
| `reviews` | Findings and evidence. |
| `exploratory` | Investigation and hypotheses. |
| `releases` | Shipment and operational history. |

Lifecycle is separate from class. An active study remains non-binding. Same-class conflicts use supersession and scope; a newer review date is not automatic precedence. The [ontology](Authoritative/Canon/Ontology/Documentation-Ontology.md) supplies complete semantics.

### Lookup and supporting artifacts

Use [catalog.json](../catalog.json) to look up active authoritative documents and templates by ID, title, summary, tags, and path. This is generated navigation, not a profile or additional authority. Repository instructions retain their narrow scopes.

Maintainer source comparisons and research are outside adopter routes. Required architectural explanations and examples are defined locally. Maintainer evidence supplies no inherited authority.

## Constraints

Do not treat planned coverage as present. Follow stated applicability and the approved core; additional prescriptions need their governing decision. Keep task routes short and accurate.

## Non-Goals

This navigation does not prescribe a project layout, activate proposals, or make every catalog entry an adopter obligation.

## Related Artifacts

- [Repository purpose](../README.md)
- [Core obligations](Authoritative/Identity/core-profile-obligations.md)
- [Ontology](Authoritative/Canon/Ontology/Documentation-Ontology.md)
- [Checks](../tools/README.md)
- [Architecture navigation](Authoritative/Canon/Architecture/README.md)
- [Domain-modeling navigation](Authoritative/Canon/DomainModeling/README.md)
- [State/persistence navigation](Authoritative/Canon/Persistence/README.md)
- [Identity/authority navigation](Authoritative/Canon/IdentityAndAuthority/README.md)
- [Worked component map](../examples/component-contract-map.md)
- [Agentic-development routes](Authoritative/Canon/AgenticDevelopment/README.md)
- [Grounded planning routes](Authoritative/Canon/Planning/README.md)
