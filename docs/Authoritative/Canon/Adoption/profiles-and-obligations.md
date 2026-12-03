---
id: craig-architecture-docs-authoritative-canon-adoption-profiles-and-obligations
title: Profiles and Obligation Resolution
summary: Separate collection breadth, adopted obligations, and optional guidance.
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
- ../../../../profiles/core.md
supersedes: []
---

# Profiles and Obligation Resolution

## Purpose

Separate collection breadth, adopted obligations, and optional guidance.

## Scope

Application guidance under the approved [core obligations](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). These decisions retain requirement ownership. The approved selection/version policy governs core activation and compatibility; release assignment and publication remain separately scoped.

## Binding Decisions

### Requirement ownership

The approved [core decision](../../Identity/core-profile-obligations.md) owns ten universal obligations and seven conditional modeling concerns. The [active profile mapping](../../../../profiles/core.md) assigns stable lookup handles to exactly those rows and concerns. It adds no guarantee. The approved [selection/version policy](../../Identity/initial-profile-and-version-policy.md) establishes `lifecycle: active`; `collection_version: null` still records that no collection release number is assigned.

A profile selects requirements and their applicability; it is not every document in the catalog. Resolve each handle to its owning active authoritative document, section and exact statement. Supporting reading explains application. Examples, aids, reviews, exploratory material and plans cannot become requirements merely by appearing in related links or a reading list.

### Conditional concerns and supplements

For each conditional concern, record whether it exists in the covered scope and why. If applicable, explain its semantics and relevant evidence at the project owner. A relationship can be a record or association when that is enough. Roles need no prescribed inheritance tree; a value need not become an entity.

Choose supplements because their technology or concern applies. Record the chosen revision, purpose and project-specific rules. Selecting Python or a database does not implicitly adopt unrelated frontend/provider mechanisms or unselected stronger guarantees. If selected guidance introduces a new obligation, its actual approval and applicability must be explicit.

### Closure

Resolve the profile, owning documents, templates and necessary explanation locally at the same snapshot. Inspect prerequisites and related artifacts without confusing navigation with obligation inheritance. Follow explicit supersession/scope; do not infer precedence from a date or renamed file.

## Constraints

Use the exact adopted revision and actual scope. A catalog, example, passing checker, or draft profile does not establish approval or conformance.

## Non-Goals

No mandatory language, model hierarchy, framework, provider, document-per-directory layout, or adoption of every catalog entry.

## Related Artifacts

- [Adoption routes](README.md)
- [Core obligations](../../Identity/core-profile-obligations.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
