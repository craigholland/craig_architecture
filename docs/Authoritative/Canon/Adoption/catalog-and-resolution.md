---
id: craig-architecture-docs-authoritative-canon-adoption-catalog-and-resolution
title: Catalog and Local Resolution
summary: Define derived navigation and resolve a complete local reading set.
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
- README.md
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../../../../profiles/README.md
supersedes: []
---

# Catalog and Local Resolution

## Purpose

Define derived navigation and resolve a complete local reading set.

## Scope

For adopters resolving document IDs and maintainers generating derived lookup. Use the [local ontology](../Ontology/Documentation-Ontology.md) to interpret class, status, scope and authority before treating any result as binding.

## Binding Decisions

### Native catalog contract

`catalog.json` uses `artifact_schema: craig-architecture-catalog-v1`. Its `governing_document` points here. `documents` contains active authoritative metadata rows (ID, title, summary, class, status, tags, template references, path); `templates` contains native template ID, version, kind and path. The purpose field explicitly denies profile authority. Rows are sorted by ID and template ID/version. Paths are relative to the snapshot root.

The source of truth is document metadata and native headers. Generate with `python tools/docs.py catalog`; verify without writing with `python tools/docs.py catalog --check`. Do not independently maintain a second set of requirement prose in the catalog. Profiles, scope and actual approval determine obligations. Authoritative worked examples in the catalog remain examples within their stated scope.

### Resolution procedure

1. Resolve the binding's full commit and selected profile at that commit.
2. Resolve a document ID through metadata/catalog to its local path. Use the ontology to check class, lifecycle, scope, actual approval and any explicit supersession.
3. Resolve the statement and applicable native metadata/content template versions. Read necessary prerequisites and explanation through local links.
4. Keep requirement-owner pointers distinct from supporting reading and optional examples. Missing or contradictory required content is a gap; do not silently use upstream HEAD or research to fill it.

The native `profiles/core.json` is a native lookup artifact governed by [profiles](../../../../profiles/README.md). Its handles do not add ordinary metadata fields. The checker compares its exact statements with the approved core owner and its active lifecycle with the approved selection-policy owner and rejects inactive, example, plan or mismatched ownership. This verifies resolution and the presence/shape of the recorded decision, not independent authentication of approval or a project's implementation.

## Constraints

Resolve against the pinned snapshot. A passing lookup does not authenticate an approval or prove conformance.

## Non-Goals

The catalog is not a second requirements owner or an adoption profile.

## Related Artifacts

- [Adoption routes](README.md)
- [Pin the binding](binding-and-scope.md)
