---
id: craig-architecture-documentation-contract
title: Documentation Local Contract
summary: Keep documentation classified, locally understandable, navigable, and explicit
  about authority.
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
- local-contract
- project-binding
related:
- ../__ai__.md
- README.md
- Authoritative/Identity/repository-authoring.md
- ../tools/README.md
- Reviews/domain-modeling-source-reconciliation.md
- Authoritative/Canon/DomainModeling/README.md
- Reviews/persistence-source-reconciliation.md
- Authoritative/Canon/Persistence/README.md
- Reviews/identity-authority-source-reconciliation.md
- Authoritative/Canon/IdentityAndAuthority/README.md
- Authoritative/Canon/AgenticDevelopment/contributor-authority.md
- Authoritative/Canon/RepoManagement/operation-authority.md
- Reviews/local-contract-source-reconciliation.md
- Authoritative/Canon/Architecture/LocalContracts/README.md
- Authoritative/Canon/AgenticDevelopment/README.md
- Reviews/agentic-development-source-reconciliation.md
- Authoritative/Canon/Planning/README.md
- Reviews/planning-source-reconciliation.md
- Reviews/assurance-source-reconciliation.md
- Authoritative/Canon/Verification/README.md
- Authoritative/Canon/CI/README.md
- Authoritative/Canon/RepoManagement/README.md
- Authoritative/Canon/Supplements/README.md
- Reviews/adoption-source-reconciliation.md
- Reviews/lighthouse-source-reconciliation.md
supersedes: []
---

# Documentation Local Contract

## Purpose

Keep documentation classified, locally understandable, navigable, and explicit about authority.

## Scope

`docs/**`, including this contract. The parent governs common repository rules. Historical studies are maintainer evidence outside adopter routes; existing research locations remain stable.

## Binding Decisions

### Architectural Rules

Use the local ontology and its class body templates. Preserve one requirements owner. Explain the approved core directly. Place proposed additional prescriptions in planning artifacts; assessments remain reviews. Reconcile relevant metadata and links with content.

Keep explicitly selected engineering standards distinct from universal core obligations. Domain native-type ownership explains the existing dependency/semantic-owner rule. Python exceptions, Protocols, absolute imports and docstrings have a selected Python scope; the Record Identity Standard and transaction ownership/lifetime standard name their own selection boundaries. Historical provenance remains in reviews, with complete local explanations in the guide.

### Allowed Dependencies

Authoritative explanations use local requirements, rationale, and supporting examples. Maintainer planning may refer to research evidence. A research source cannot redefine the guide or supply missing consumer instructions.

### Public API / Key Exports

`docs/README.md` supplies eight engineering-objective routes with a starting set, conditional owners and stopping points. The Adoption bridge separates using a practice from binding and assessing the approved core. The architecture index routes detailed design decisions. The local ontology defines document semantics and templates. Architecture, domain-modeling, persistence, and identity/authority guides explain approved obligations and applicable optional patterns; the Identity core decision still owns minimum requirements. Agentic-development guidance adds portable models, selectable patterns, and practical procedures under the scoped contributor-authority owner. Planning guidance connects objective-specific discovery, architecture assessment, coherent decomposition, worker intake and assembled handoff to these existing owners. Verification/CI, operation and supplement explanations preserve these owners; stronger state, authority, automation and assurance/stack guarantees remain unselected for the initial shared core; the core selection/version policy is approved. Adoption guidance resolves the exact core mapping without activating those choices.

### File Index

- `Authoritative/Canon/Ontology/`: class semantics and native templates.
- `Authoritative/Canon/Architecture/`: principles, design, boundaries, components, behavior/state, evolution, and focused local-contract discovery/reconciliation/verification/adoption guidance. This parent contract covers the coherent documentation subtree.
- `Authoritative/Canon/DomainModeling/`: vocabulary/context mapping, native semantic-type ownership, identity/values, participation/relationships, time/correction, consistency, construction, and work/events. The parent documentation contract covers this coherent subtree.
- `Authoritative/Canon/Persistence/`: state/projections, storage, explicitly selectable record identity and transaction ownership/lifetime rules, concurrency, temporal storage, publication, schema evolution, and recovery. This parent contract covers the coherent subtree.
- `Authoritative/Canon/IdentityAndAuthority/`: identity/authentication, acting context/policy, resource scope, evidence freshness, delegation/privilege, attribution, and authority boundaries. This parent contract covers the coherent subtree.
- `Authoritative/Canon/AgenticDevelopment/`: scoped contributor-authority owner, task routes, glossary, composition, role/skill catalogs, protocols/workflows, capacity, materialization, and drift/validation. This parent documentation contract covers the coherent subtree.
- `Authoritative/Canon/Planning/`: readiness, relevant discovery, architecture assessment, dependency-aware decomposition, code-shape review, bounded task intake, and assembled handoff. This parent contract covers the coherent subtree.
- `Authoritative/Canon/Verification/` and `Authoritative/Canon/CI/`: scoped proof/review, freshness, profiles, packet and automation-trust guidance.
- `Authoritative/Canon/RepoManagement/`: existing operation authority owner plus topic-specific principal, target, audit and delegated-maintenance routes.
- `Authoritative/Canon/Supplements/`: bounded Python/ORM, frontend/tooling/desktop, GitHub and runtime-projection guidance, including the selected Python implementation standard and its fixture mappings. This parent contract covers these coherent guide subtrees.
- `Authoritative/Canon/Adoption/`: independent practice discovery and formal adoption routes; pinned scope, profile resolution, deviations/gaps, upgrades, derived navigation and diagnostic consumer closure.
- `Authoritative/Identity/`: governing decisions and repository-specific authoring.
- `Planning/maintainer-entry.md`: current execution and checks with prior buildout and provenance kept separate from consumer routes.
- `Planning/buildout-status.md`: initial buildout checkpoint and current follow-through.
- `Reviews/assurance-source-reconciliation.md`: current WP09–WP11 coverage, reading/routing limits, native example/schema and local fixture observations, and author evidence. Earlier assessments retain their original scope.
- `Reviews/lighthouse-source-reconciliation.md`: additional H02–H08 requirement-level reconciliation and native provenance/check evidence; earlier assessments are retained unchanged.

### Known Gaps / Future-State Notes

The integrated breadth and bounded source treatments are complete; the core selection/version policy is approved. Historical scenario reviews keep their original subjects. The [DACE assessment](Reviews/dace-12-integrated-assessment.md) links the frozen paired trials and separates architectural passes from protocol and measurement limits. Craig [accepted G7](Reviews/dace-g7-acceptance.md) with those limits; this does not establish the reading target. Formal shipment and production/runtime certification remain outside this documentation pass.

### Cross-Folder Contracts

Metadata changes affecting indexed documents require catalog regeneration. Links in a consumer route must resolve to supplied material. The tool checks structure and references; authors assess consistency and adequacy.

### Verification Contract

Run from the repository root after the environment setup in the tool instructions:

```text
python tools/docs.py check
python tools/docs.py sources
python tools/check_examples.py
python tools/adoption.py check
```

Fix or report failures against their owner. Reconcile this section when the actual checks change.

### Verification Evidence

The [integrated readiness assessment](Reviews/wp13-readiness-assessment.md) records approved core/compatibility selection, completed bounded source treatment, actual author/root/independent checks, six scenario types and fresh approved-policy repeats. Older assessments retain their exact subjects. Check passes are structural/behavioral evidence within stated scope; same-host model reviews, logical context confinement and selected fixture execution do not establish production certification or publication authority.

The [H02–H08 reconciliation](Reviews/lighthouse-source-reconciliation.md) records additional selected guidance and actual fixture execution without changing prior evidence or asserting independent review.

## Constraints

Preserve inherited authority and reconcile affected sections as current contracts. Dates and check passes do not grant approval or prove semantic correctness.

## Non-Goals

This local binding does not prescribe a consumer's toolchain, authorize publication, or turn known gaps into completed-task history.

## Related Artifacts

- [Parent contract](../__ai__.md)
- [Navigation](README.md)
- [Repository authoring](Authoritative/Identity/repository-authoring.md)
- [Tool instructions](../tools/README.md)
