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
last_reviewed: '2026-12-02'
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
- Planning/buildout-status.md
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
supersedes: []
---

# Documentation Navigation

## Purpose

Help readers find applicable requirements and a next action without reading the entire collection for each task.

## Scope

The current buildout. Approved decisions, ontology, and core explanations are available. Domain-modeling, state/persistence, and identity/authority explanations with worked cases are available. Scoped contributor/repository authority owners, focused local-contract guidance, and portable agentic-development models, catalogs, protocols, workflow patterns, aids, and worked cases are supplied. Grounded discovery/planning, architecture assessment, task intake, dependency/cohesion review, and assembled handoff guidance are also supplied. Verification/CI, repository/provider, and selected language/technology supplements are supplied, including locally validated evidence examples and a runnable Python/ORM fixture. Profile/adoption integration and independent readiness work continue under the plan. This is not yet the complete initial release.

## Binding Decisions

### Choose a task route

| Task | Read in order | Result |
| --- | --- | --- |
| Understand architecture | [Principles](Authoritative/Canon/Architecture/principles.md), [boundaries](Authoritative/Canon/Architecture/boundaries-and-composition.md), [evolution](Authoritative/Canon/Architecture/evolution-and-reviewability.md). | Understand ownership, dependencies, behavior, and proportionate structure. |
| Choose detailed architecture guidance | [Architecture decision routes](Authoritative/Canon/Architecture/README.md). | Read only the topics needed for the change. |
| Map components or a shared capability | [Components and contracts](Authoritative/Canon/Architecture/components-and-contracts.md), [map aid](../templates/component-contract-map.md), [worked map](../examples/component-contract-map.md). | Trace meaning, public contracts, source dependencies, and actual implementation. |
| Choose or change a domain model | [Domain decision routes](Authoritative/Canon/DomainModeling/README.md), affected project contract, [decision aid](../templates/domain-model-decision.md) if useful. | Select only applicable patterns and explain meaning, alternatives, and evidence. |
| Examine state or external effects | [Persistence decision routes](Authoritative/Canon/Persistence/README.md), relevant topic, applicable project contract. | Explain ownership, storage, consistency, history, publication, and recovery guarantees actually promised. |
| Decide who may act or explain an action | [Identity/authority routes](Authoritative/Canon/IdentityAndAuthority/README.md), applicable policy owner and project contract. | Distinguish identity, acting context, evidence, target scope, freshness, and accountability. |
| Perform or organize agent work | [Agentic task routes](Authoritative/Canon/AgenticDevelopment/README.md), [authority owner](Authoritative/Canon/AgenticDevelopment/contributor-authority.md), affected local contract. | Choose direct work, optional authorized delegation, useful records, and honest return/integration. |
| Discover, plan, or intake a change | [Planning task routes](Authoritative/Canon/Planning/README.md), relevant architecture/contract owner, [task aid](../templates/bounded-task-plan.md) when useful. | Ground the objective in actual surfaces, choose bounded work and evidence, and preserve authority through handoff. |
| Verify or review a change | [Verification routes](Authoritative/Canon/Verification/README.md), relevant contract, [CI routes](Authoritative/Canon/CI/README.md) for selected profiles. | Meaningful checks, inspected evidence, actual independence and honest freshness/gaps. |
| Perform a repository operation | [Operation routes](Authoritative/Canon/RepoManagement/README.md), actual project binding and authorization. | Identify operation/target/principal, relevant conditions and actual result. |
| Apply a selected technology | [Supplement routes](Authoritative/Canon/Supplements/README.md), actual stack/project contract. | Use bounded mechanisms and tested example scope without redefining the core. |
| Establish adoption scope | [Core obligations](Authoritative/Identity/core-profile-obligations.md), [approval policy](Authoritative/Identity/approval-and-deviation-policy.md), applicable architecture guidance. | Identify obligations, choices, and honest gaps. A published profile is pending. |
| Change a component/capability | Its local contract, [boundaries](Authoritative/Canon/Architecture/boundaries-and-composition.md), [evolution](Authoritative/Canon/Architecture/evolution-and-reviewability.md). | Find ownership, preserve dependencies, and choose meaningful checks. |
| Create/reconcile a contract | [Contract task routes](Authoritative/Canon/Architecture/LocalContracts/README.md), applicable guide/aid, nearest binding. | Discover coherent scope; reconcile current truth; preserve rules; verify actual inputs and limits. |
| Make a cross-boundary change | [Change walkthrough](../examples/multi-boundary-change.md), affected project owners and contracts. | Reconcile the assembled behavior and evidence without importing an example's model wholesale. |
| Interpret/author a document | [Ontology](Authoritative/Canon/Ontology/Documentation-Ontology.md), [composition](Authoritative/Canon/Ontology/README.md), topic owner. | Choose class, template, and safe-use boundary. |
| Work in this repository | [Contributor entry](../AGENTS.md), [root contract](../__ai__.md), [repository authoring](Authoritative/Identity/repository-authoring.md), child contract. | Make and verify a scoped change. |
| Continue buildout | [Approved plan](Planning/initial-release-buildout.md), [work status](Planning/buildout-status.md). | Select available work and its approval boundary. Maintainer route only. |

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

Maintainer source comparisons and research are outside adopter routes. Required architectural explanations and examples are defined locally. Research reconciliation uses the plan's input routes; those inputs supply no inherited authority.

## Constraints

Do not treat planned coverage as present. Follow stated applicability and the approved core; additional prescriptions need their governing decision. Keep task routes short and accurate.

## Non-Goals

This navigation does not prescribe a project layout, activate proposals, or make every catalog entry an adopter obligation.

## Related Artifacts

- [Repository purpose](../README.md)
- [Core obligations](Authoritative/Identity/core-profile-obligations.md)
- [Ontology](Authoritative/Canon/Ontology/Documentation-Ontology.md)
- [Checks](../tools/README.md)
- [Work status](Planning/buildout-status.md)
- [Architecture navigation](Authoritative/Canon/Architecture/README.md)
- [Domain-modeling navigation](Authoritative/Canon/DomainModeling/README.md)
- [State/persistence navigation](Authoritative/Canon/Persistence/README.md)
- [Identity/authority navigation](Authoritative/Canon/IdentityAndAuthority/README.md)
- [Worked component map](../examples/component-contract-map.md)
- [Agentic-development routes](Authoritative/Canon/AgenticDevelopment/README.md)
- [Grounded planning routes](Authoritative/Canon/Planning/README.md)
