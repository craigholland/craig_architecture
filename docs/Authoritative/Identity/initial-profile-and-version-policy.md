---
id: craig-architecture-docs-authoritative-identity-initial-profile-and-version-policy
title: Core Profile and Collection Version Policy
summary: Records the approved core selection, optional guidance boundary and compatibility
  rules.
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
- core-profile-obligations.md
- approval-and-deviation-policy.md
- ../../../profiles/core.md
- ../Canon/Adoption/version-and-compatibility.md
supersedes: []
---

# Core Profile and Collection Version Policy

## Purpose

Establish the approved core profile and collection compatibility policy under Craig Holland's authority.

## Scope

Core adoption, shared collection evolution, independent native template/schema versions and deliberately pinned upgrades. Craig approved the recommendation on 2026-12-02 after its plain-language explanation. The assessed decision bundle was `0883d5e93f24dc1abbe7c766abea661825051067`; the operative meaning is supplied completely here.

## Binding Decisions

### Approved core profile

The [core obligation owner](core-profile-obligations.md) owns ten universal obligations and seven conditional concerns. The active [core profile](../../../profiles/core.md) maps them exactly, in source order, to stable handles U01–U10 and C01–C07. Its [native lookup](../../../profiles/core.json) is a reference mapping, not a second requirements owner. Supporting reading and catalog membership do not add obligations. A universal obligation cannot be inapplicable; a conditional concern needs an actual scope-specific reason.

The profile is approved and active at its pinned revision. No collection release number is assigned yet. A pilot can bind the exact source commit and state its unreleased scope and gaps; it must not invent a published version or conformance result.

### Initial shared scope and stronger choices

The first shared core stays at the approved minimum. Comprehensive explanation and useful optional aids remain available. No additional shared guarantee is activated for projection reconstruction, recoverable publication intent, exact historical decision preservation, detailed migration contracts, formal protected-operation records, authority freshness/revocation promises, detailed delegation/privileged-path controls, retained operation evidence, universal machine-readable handoffs, generated-asset/drift gates, formal orchestration machinery, standardized CI/QA packet gates, provider-principal isolation, or mandatory technology conventions.

Those practices can support appropriate project-specific stronger contracts through the project's governance. Existing core duties remain binding, and a project must state and demonstrate its actual promises. Future shared guarantee profiles need their own concrete applicability, requirements, evidence, compatibility and eligible approval. No common runtime, model hierarchy, role roster, provider or toolchain follows from core adoption.

### Collection compatibility rules

Use semantic major.minor.patch classification by actual effect:

| Class | Meaning | Example |
| --- | --- | --- |
| Major | A changed obligation or meaning can invalidate previously conforming covered behavior; includes tightened applicability, removed supported obligations/interfaces, changed reserved approval or incompatible ontology interpretation. | A new universal model or tool requirement, or weakening a reserved approval boundary. |
| Minor | A compatible, explicitly opt-in addition leaves existing selected obligations intact. | A new optional supplement/profile with separate selection. |
| Patch | A correction preserves architectural and schema meaning. | Repair a link or clarify wording without changing a requirement. |

Edit size, file count or an author's label cannot override the effect. Inspect actual downstream scope and changed owners. A later upstream release never changes a project's pinned obligations automatically.

### Distinct version identities

Collection version, full immutable source commit, selected profile and native metadata/content template/schema versions are separate facts. A collection release does not reset native versions. Unsupported formats need explicit handling rather than silent latest-version interpretation. Stable handles retain traceability through explicit supersession and scope.

The proposed first comprehensive label is **1.0.0**. It remains unassigned until a separately authorized release task selects the exact approved revision, destination, included artifacts and permitted operations. Content approval is separate from tagging, publication and promotion.

### Deliberate upgrades

Compare exact old/new snapshots, selected requirements/applicability, templates/schemas, local bindings, affected consumers, deviations and gaps. Verify local closure and relevant changed behavior; record review/decision against the assessed state. Keep the existing binding effective until the project-authorized switch. Material changes after review/approval require reassessment of affected evidence.

## Constraints

The approved core, ontology and approval policy retain their meaning and owners. An active profile, example, hash or passing check does not prove project conformance, source authentication, independent review or release shipment. Claim only demonstrated scope and retain actual gaps.

## Non-Goals

This decision does not mandate the stronger optional mechanisms, activate a technology stack, grant provider permissions, assign the release number, or authorize publication.

## Related Artifacts

- [Core obligations](core-profile-obligations.md)
- [Approval policy](approval-and-deviation-policy.md)
- [Core profile](../../../profiles/core.md)
- [Version and upgrade guidance](../Canon/Adoption/version-and-compatibility.md)
