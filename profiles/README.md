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

The core mapping is approved and active under its existing obligation owner. The collection has no assigned release version.

## Binding Decisions

[Core profile](core.md) explains [core.json](core.json), native format `craig-architecture-profile-v1`. The [selection/version policy](../docs/Authoritative/Identity/initial-profile-and-version-policy.md) owns active selection and compatibility. This document owns the local lookup format; the approved [core decision](../docs/Authoritative/Identity/core-profile-obligations.md) owns requirement meaning.

Fields are `artifact_schema`, `id`, `lifecycle`, `collection_version`, `owner` (document ID/path), `requirements` and `supporting_reading`. Each requirement has a unique stable `id`, `kind` (universal/conditional), exact `name`/`statement`, and an `owner` with document ID/path/fragment. Conditional statements include their concern label. Handles are stable lookup names, not ontology metadata axes. Supporting IDs resolve to active authoritative explanations and do not introduce obligations. No transitive requirement inheritance is implied by related links. `candidate` identifies a draft selection; `active` requires the local approved selection-policy owner.

The checker compares all ten rows and seven concerns to the actual approved owner in order, checks unique IDs and canonical ownership, and checks candidate or approved-active lifecycle against its actual owning decision. An invented assigned collection version is rejected; null explicitly represents the unreleased collection. It does not authenticate approval. Additional shared guarantees remain unselected under the approved initial scope.

## Constraints

Active profile lifecycle and null collection version are distinct: approval is recorded while shipment remains unassigned. Full revision pinning belongs in the consuming binding, avoiding a circular self-commit field.

## Non-Goals

No mandatory stack, domain hierarchy, roster, CI packet or adoption of every catalog entry.

## Related Artifacts

- [Approved selection/version policy](../docs/Authoritative/Identity/initial-profile-and-version-policy.md)

- [Core profile](core.md)
- [Resolution](../docs/Authoritative/Canon/Adoption/catalog-and-resolution.md)
