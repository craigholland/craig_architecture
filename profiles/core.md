---
id: craig-architecture-profiles-core
title: Core Profile
summary: Select the approved ten universal obligations and seven conditional concerns
  without additional shared guarantees.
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
- initial-release
- readiness
related:
- core.json
- README.md
- ../docs/Authoritative/Identity/core-profile-obligations.md
- ../docs/Authoritative/Identity/initial-profile-and-version-policy.md
supersedes: []
---

# Core Profile

## Purpose

Provide the active core selection and stable requirement lookup.

## Scope

The [approved selection/version policy](../docs/Authoritative/Identity/initial-profile-and-version-policy.md) and [core obligation owner](../docs/Authoritative/Identity/core-profile-obligations.md) govern. The profile is active; the collection has no assigned release number.

## Binding Decisions

[core.json](core.json) maps U01–U10 one-to-one to the ten universal rows and C01–C07 one-to-one to the seven conditional concerns at their approved owner. Exact statements, applicability kinds and owning section pointers are checked. The [profile directory](README.md) defines the native lookup format.

Account for every universal obligation. Explain each conditional concern when present or give a scope-specific inapplicability reason. Supporting reading, examples, aids and catalog membership do not expand this selection. Technology, domain representation and local stronger rules remain applicable project choices under their governance.

Pin the full source commit and supplied profile content. Collection version is currently null/unreleased; do not invent a published release or automatically claim conformance. The separately approved compatibility policy governs deliberate evolution; native templates and schemas retain their own versions.

## Constraints

The existing core decision remains the requirements owner. No stronger state, authority, automation, assurance, provider or stack guarantee is selected by association. Actual unmet obligations remain gaps.

## Non-Goals

No required language, uniform model/inheritance tree, runtime, role roster or CI packet. Approval of this profile does not publish a collection release.

## Related Artifacts

- [Native mapping](core.json)
- [Profile directory](README.md)
- [Core owner](../docs/Authoritative/Identity/core-profile-obligations.md)
- [Selection/version policy](../docs/Authoritative/Identity/initial-profile-and-version-policy.md)
