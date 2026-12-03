---
id: craig-architecture-docs-authoritative-canon-adoption-version-and-compatibility
title: Version Binding and Upgrade Assessment
summary: Keep obligations stable across upstream evolution and assess upgrades deliberately.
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
- ../../../../templates/upgrade-assessment.md
supersedes: []
---

# Version Binding and Upgrade Assessment

## Purpose

Keep obligations stable across upstream evolution and assess upgrades deliberately.

## Scope

Application guidance under the approved [core obligations](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). These decisions retain requirement ownership. The approved selection/version policy governs core activation and compatibility; release assignment and publication remain separately scoped.

## Binding Decisions

### Stable adoption

An adoption binds immutable content. A later upstream branch, tag or release does not change that binding automatically. Capture the source commit and local snapshot/digest where appropriate. Release label, collection version, native ontology template versions and supporting schema versions are distinct facts; none can substitute for another.

This collection has no assigned first release label yet. The [approved selection/version policy](../../Identity/initial-profile-and-version-policy.md) establishes semantic major.minor.patch classification by actual effect. Major changes can invalidate previously conforming covered behavior; minor additions must be compatible and explicitly opt-in; patches preserve meaning. The proposed first label is 1.0.0, still unassigned until a separately authorized release task. An unassigned or draft value is not a published release, even if its local files validate.

### Assess before switching

Use the [upgrade aid](../../../../templates/upgrade-assessment.md) to compare two exact commits, selected profiles and requirement owners, including additions/removals, applicability, approval rules, template/schema changes, renames and supersession. Record project effects, impacted contracts/consumers/tests, deviations, migration work and explicit claim limits. A compatibility label is supporting information; inspect the actual effect on the adopting scope.

Keep the old binding effective until the project-authorized switch. Verify the new local closure, meaningful affected behavior and evidence against the actual candidate. Record approval and the resulting binding. If migration is staged, distinguish covered and pending areas and retain a usable prior snapshot/recovery path where needed.

### Independent versions

Metadata and content templates retain the versions declared in their native headers. An ordinary authoring aid is pinned guide content, not an extra template-version axis. A changed JSON format needs its governing document and native format/version treatment; silently interpreting an unsupported format as the latest one can misstate a binding.

## Constraints

Use the exact adopted revision and actual scope. A catalog, example, passing checker, or draft profile does not establish approval or conformance.

## Non-Goals

No mandatory language, model hierarchy, framework, provider, document-per-directory layout, or adoption of every catalog entry.

## Related Artifacts

- [Adoption routes](README.md)
- [Core obligations](../../Identity/core-profile-obligations.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
