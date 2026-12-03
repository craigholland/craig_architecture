---
id: craig-architecture-docs-authoritative-canon-adoption-binding-and-scope
title: Binding and Adoption Scope
summary: Make adoption inspectable without creating a large parallel specification.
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
- ../../../../templates/project-binding.md
supersedes: []
---

# Binding and Adoption Scope

## Purpose

Make adoption inspectable without creating a large parallel specification.

## Scope

Application guidance under the approved [core obligations](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). These decisions retain requirement ownership. The approved selection/version policy governs core activation and compatibility; release assignment and publication remain separately scoped.

## Binding Decisions

### One concise starting record

Use the [binding aid](../../../../templates/project-binding.md) or an equivalent ontology-compliant record. Identify the collection/repository, immutable full commit, assigned release label if any, selected profile revision, covered paths or capabilities, exclusions, accountable owner and relevant local contracts. A branch, tag name, URL or current checkout alone can move; retain the resolved commit and locally available content.

Separate intended adoption from demonstrated conformance. An unreleased snapshot can support a pilot, but it has no invented release number. Distinguish the active core selection from the still-unreleased collection and record any actual pending decisions. Account for every universal obligation and consider each conditional concern. A conditional concern may be inapplicable with a scope-specific reason; an unmet universal obligation is a gap.

### Keep the record small

The [compact counting-project record](../../../../examples/compact-adoption-record.md) shows an inspectable short form. A custom machine schema/checker is optional; group related reasons and link existing evidence when that stays clear.

Link the actual rule/state/contract owners rather than copy the entire guide. One short binding and a coherent parent contract can be sufficient for a small project. Preserve necessary constraints and evidence, not repeated paperwork. Update affected facts when scope, implementation or authority changes.

Incremental adoption identifies what is covered now, excluded surfaces, migration owner and next acceptance condition. Excluding a surface cannot support a claim about that surface. A local choice of representation, directory tree or technology needs no deviation unless it departs from an applicable requirement.

## Constraints

Use the exact adopted revision and actual scope. A catalog, example, passing checker, or draft profile does not establish approval or conformance.

## Non-Goals

No mandatory language, model hierarchy, framework, provider, document-per-directory layout, or adoption of every catalog entry.

## Related Artifacts

- [Adoption routes](README.md)
- [Core obligations](../../Identity/core-profile-obligations.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
