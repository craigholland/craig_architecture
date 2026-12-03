---
id: craig-architecture-root-contract
title: Repository Local Contract
summary: Govern a self-contained architecture guide and its documentation buildout.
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
- local-contract
- project-binding
related:
- AGENTS.md
- docs/__ai__.md
- tools/__ai__.md
- tools/README.md
- docs/Authoritative/Identity/approval-and-deviation-policy.md
- docs/Reviews/domain-modeling-source-reconciliation.md
- docs/Reviews/persistence-source-reconciliation.md
- docs/Reviews/identity-authority-source-reconciliation.md
- docs/Reviews/local-contract-source-reconciliation.md
- docs/Reviews/agentic-development-source-reconciliation.md
- docs/Reviews/planning-source-reconciliation.md
- docs/Reviews/assurance-source-reconciliation.md
- docs/Reviews/adoption-source-reconciliation.md
supersedes: []
---

# Repository Local Contract

## Purpose

Govern a self-contained architecture guide and its documentation buildout.

## Scope

All tracked repository files, excluding generated `.venv/**`, `.git/**`, and Python caches. The documentation and tools contracts refine their subtrees. The root also covers `templates/**`, `examples/**`, `profiles/**`, and the generated catalog.

## Binding Decisions

### Architectural Rules

Craig owns architectural meaning. Apply the approved core and approval policy. Keep reader-facing guidance independent of authoring sources. New normative prescriptions require their governing decision; routine work within the approved buildout proceeds under existing authorization.

### Allowed Dependencies

Reader guidance may depend on local canon, approved decisions, and self-contained examples. Tool implementation may use its declared development dependency. Required meaning cannot come from another repository or publication.

### Public API / Key Exports

`AGENTS.md` routes contributors. `docs/README.md` routes readers. `profiles/core.json` is the active lookup of the existing approved obligations; `catalog.json` is derived lookup. `tools/docs.py` supplies check/catalog/source operations, not architectural approval.

### File Index

- `README.md`: purpose, authority, current scope.
- `docs/Authoritative/Identity/`: approved decisions and repository bindings.
- `docs/Authoritative/Canon/`: local ontology and focused architecture guidance within the approved core.
- `docs/Planning/`: execution intent and source coverage.
- `tools/`: checker implementation and regressions.
- `templates/`: contextual authoring aids, including adoption/deviation/upgrade records.
- `profiles/`: active core mapping and native lookup format.
- `examples/`: self-contained architecture, domain, state, authority, approval, local-contract, agentic-development, grounded planning, operation and verification cases. It also owns self-contained evidence schemas/packets and the optional installed Python/ORM fixture, with explicit proof limits.

### Known Gaps / Future-State Notes

The integrated first-edition readiness assessment and trial evidence are recorded. The core profile and compatibility policy are approved; the collection version and formal shipment remain unassigned. Selected technology guidance and local fixtures exist; cross-platform/frontend/provider/runtime execution is not established. Source hosting is established through the initial authorized push; hosted CI and a formal versioned release are not established.

### Cross-Folder Contracts

Documentation metadata drives the catalog. Tool implementation must preserve class and template semantics. Source disposition records remain outside consumer navigation. Root coverage delegates documentation and tooling details to their child contracts.

### Verification Contract

Run from the repository root after the environment setup in the tool instructions:

```text
python tools/docs.py check
python tools/docs.py sources
python tools/check_examples.py
python tools/adoption.py check
python -m unittest discover -s tools -p "test_*.py"
```

Fix or report failures against their owner. Reconcile this section when the actual checks change.

### Verification Evidence

The [integrated readiness assessment](docs/Reviews/wp13-readiness-assessment.md) records approved core/compatibility selection, completed bounded source treatment, actual author/root/independent checks, six scenario types and fresh approved-policy repeats. Older assessments retain their exact subjects. Check passes are structural/behavioral evidence within stated scope; same-host model reviews, logical context confinement and selected fixture execution do not establish production certification or publication authority.

## Constraints

Preserve inherited authority and reconcile affected sections as current contracts. Dates and check passes do not grant approval or prove semantic correctness.

## Non-Goals

This local binding does not prescribe a consumer's toolchain, authorize publication, or turn known gaps into completed-task history.

## Related Artifacts

- [Contributor entry](AGENTS.md)
- [Documentation contract](docs/__ai__.md)
- [Tool contract](tools/__ai__.md)
- [Tool setup](tools/README.md)
- [Approval policy](docs/Authoritative/Identity/approval-and-deviation-policy.md)
