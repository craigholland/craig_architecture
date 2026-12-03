---
id: craig-architecture-profiles-readme
title: Profile Directory
summary: Resolve adopted obligations independently of broad navigation.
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
- core.md
- ../docs/Authoritative/Identity/core-profile-obligations.md
- ../docs/Authoritative/Canon/Adoption/catalog-and-resolution.md
supersedes: []
---

# Profile Directory

## Purpose

Keep profile selection explicit and inspectable.

## Scope

The core mapping is a reviewable candidate under an already approved obligation owner. No published profile or assigned collection version exists.

## Binding Decisions

[Core candidate](core.md) explains [core.json](core.json), native format `craig-architecture-profile-v1`. The document owns this local lookup format; the approved [core decision](../docs/Authoritative/Identity/core-profile-obligations.md) owns requirement meaning.

Fields are `artifact_schema`, `id`, `lifecycle`, `collection_version`, `owner` (document ID/path), `requirements` and `supporting_reading`. Each requirement has a unique proposed `id`, `kind` (universal/conditional), exact `name`/`statement`, and an `owner` with document ID/path/fragment. Conditional statements include their concern label. Handles are candidate stable lookup names, not ontology metadata axes. Supporting IDs resolve to active authoritative explanations and do not introduce obligations. No transitive requirement inheritance is implied by related links.

The checker compares all ten rows and seven concerns to the actual approved owner in order, checks unique IDs and canonical ownership, and rejects a changed lifecycle/version until tooling is deliberately updated for an approved profile. It does not infer approval. Additional profiles and stronger guarantee selections are absent rather than implicitly adopted.

## Constraints

Candidate lifecycle and null collection version are intentional. Full revision pinning belongs in the consuming binding, avoiding a circular self-commit field.

## Non-Goals

No mandatory stack, domain hierarchy, roster, CI packet or adoption of every catalog entry.

## Related Artifacts

- [Core candidate](core.md)
- [Resolution](../docs/Authoritative/Canon/Adoption/catalog-and-resolution.md)
