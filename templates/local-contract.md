---
id: craig-architecture-local-contract-authoring-aid
title: Local Contract Authoring Aid
summary: Provides an ontology-compliant starting shape for a scoped local contract
  without imposing a universal project layout.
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
- local-contracts
- authoring-aid
- example
related:
- ../docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md
- ../docs/Authoritative/Canon/Ontology/README.md
- ../__ai__.md
- ../docs/Authoritative/Canon/Architecture/LocalContracts/README.md
- contract-reconciliation.md
supersedes: []
---

# Local Contract Authoring Aid

## Purpose

Help a project express a useful local contract with limited authoring effort.

## Scope

An illustrative authoring aid for [local contracts](../docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md). Adapt the scope and details to actual responsibilities. The example follows the local ontology; it is not an additional universal schema or mandatory section naming convention.

## Binding Decisions

### Fill and reconcile

Identify the owner and inherited guidance first. A parent can cover the coherent area; add a child only where distinct responsibility/rules/checks make it useful. Fill only the facts and rules the scope needs. Use actual exports and commands. Replace placeholders before adopting the artifact. Reconcile a whole affected section rather than accumulating completion notes.

````markdown
---
id: project-area-contract
title: Area Local Contract
summary: Describes the area's responsibility and change boundaries.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: draft
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
owners: [accountable-owner]
tags: [local-contract]
related: []
supersedes: []
---

# Area Local Contract

## Purpose

<What this area owns and why.>

## Scope

<Included paths, exclusions, parent guidance, and child ownership.>

## Binding Decisions

### Architectural Rules

<Applicable invariants and governing owners.>

### Allowed Dependencies

<Permitted dependencies and important forbidden coupling.>

### Public API / Key Exports

<Public surfaces and expected consumers.>

### File Index

<A few useful orientation points, when needed.>

### Known Gaps / Future-State Notes

<Current unresolved limitations and relevant decisions.>

### Cross-Folder Contracts

<Concrete assumptions across owned boundaries.>

### Verification Contract

<Prerequisites, working directory, actual checks, and handling of failures.>

### Verification Evidence

<Where checked state, actual outcomes, actor, and proof limits are recorded.>

## Constraints

<Inherited authority and hard limits.>

## Non-Goals

<Responsibilities outside this scope.>

## Related Artifacts

<Real governing and neighboring artifacts.>
````

### Reconciliation and version binding

Use the [decision aid](contract-reconciliation.md) to distinguish an accurate unchanged contract, a current-fact update, drift repair, and a governing decision. Keep evidence of checks separate from prose truth. A last-reviewed date is not an automated result, and a last-verified record needs actual checked inputs/results.

This aid is ordinary guide content pinned with the selected repository revision. The referenced native metadata/content templates retain their own declared versions; copying the aid creates neither an extra ontology axis nor automatic approval. Adapt validators/runners to the adopted section hierarchy instead of assuming a different layout will be discovered.

### Adoption

The example's `draft` status does not authorize its proposed rules. Apply the project's approval process, supply actual metadata, and keep adopted decisions explicit. Use the root or a parent contract when that gives sufficient coverage. Keep detailed shared procedures at their owner and link to them.

## Constraints

Technical verification and architectural approval are distinct. A local contract cannot weaken an inherited rule merely by editing its text. This aid does not create additional document metadata or template-version axes.

## Non-Goals

No boilerplate contract per directory, invented check command, or automatic approval by copying this example is required or implied.

## Related Artifacts

- [Local contracts](../docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md)
- [Contract task routes](../docs/Authoritative/Canon/Architecture/LocalContracts/README.md)
- [Reconciliation aid](contract-reconciliation.md)
- [Metadata and content templates](../docs/Authoritative/Canon/Ontology/README.md)
- [Repository-specific layout example](../__ai__.md)
