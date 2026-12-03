---
id: craig-architecture-examples-local-contract-subtree
title: A Small Governed Subtree
summary: Show coherent parent coverage and useful child refinement in a neutral project.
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
- adoption
- navigation
related:
- ../templates/local-contract.md
- ../docs/Authoritative/Canon/Architecture/LocalContracts/README.md
- local-contract-reconciliation.md
- ../docs/Authoritative/Canon/Adoption/consumer-snapshots.md
supersedes: []
---

# A Small Governed Subtree

## Purpose

Show useful local governance with few contracts.

## Scope

A complete illustrative counting tool. Paths and commands below describe the example design, not executed verification or a required consumer layout.

## Binding Decisions

### Ownership tree

```text
README.md              project entry and binding
__ai__.md              parent contract: count semantics, dependencies, verification
src/counts.py          pure count function, covered by parent
tests/test_counts.py   behavioral cases, covered by parent
adapters/
  __ai__.md            adapter translation and filesystem error policy
  file_counts.py       optional input conversion, covered by child
```

The parent owns integer count meaning and forbids I/O in the pure function. It lists `total_count(values)` as the public surface, rejects booleans/negative values, covers `src/` and `tests/`, and excludes generated caches. Its verification contract names `python -m unittest discover -s tests` from the project root with Python installed. Evidence records the actual checked state/results separately. These are illustrative facts to reconcile against implementation before adoption.

The adapter child inherits the count rule and refines input translation, dependency direction, filesystem failure behavior and its own tests. A nested adapter helper remains covered unless its responsibility actually needs a separate contract. The domain function never imports the filesystem adapter. Cross-folder assumptions specify that adapters validate external representation and pass actual integer quantities to the domain.

### Reconcile a change

Adding a meaningful regression case can leave the reviewed parent contract accurate. Changing the exported function, accepted inputs or failure policy requires inspecting callers, adapter translation, tests and the affected contract sections together. A local edit cannot authorize a weaker inherited invariant. Record current known gaps separately from completed work.

The contract uses the local ontology and the [authoring aid](../templates/local-contract.md), with responsibilities, dependencies, public surface, scope/index, known gaps, cross-folder assumptions, verification contract and evidence. One parent covers the coherent source/test subtree. The generated [consumer example](../docs/Authoritative/Canon/Adoption/consumer-snapshots.md) supplies a runnable smaller design without the optional adapter; generating files is not evidence that its tests ran.

### Proof limits

A structural checker can inspect supported metadata, section shape and links. It cannot establish every scope exclusion, implementation fact, absent dependency or semantic invariant. Actual source inspection, meaningful execution and scoped review remain necessary.

## Constraints

This is an example design, not an adopted application policy, production framework or agent adherence trial.

## Non-Goals

No contract per directory, source research, live provider configuration or invented check result.

## Related Artifacts

- [Contract routes](../docs/Authoritative/Canon/Architecture/LocalContracts/README.md)
- [Reconciliation cases](local-contract-reconciliation.md)
