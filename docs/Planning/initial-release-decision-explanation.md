---
id: craig-architecture-docs-planning-initial-release-decision-explanation
title: First Release Choices in Plain Language
summary: Explain the minimum core, conditional concerns, stronger options and version
  rules before requesting approval.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: archived
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- initial-release
- readiness
related:
- initial-release-decision-bundle.md
- ../Authoritative/Identity/core-profile-obligations.md
- wp13-execution.md
- ../Authoritative/Identity/initial-profile-and-version-policy.md
supersedes: []
---

# First Release Choices in Plain Language

## Objective

Make the proposed decision understandable without internal candidate labels.

## Inputs

The approved [minimum core](../Authoritative/Identity/core-profile-obligations.md), [approval policy](../Authoritative/Identity/approval-and-deviation-policy.md), and exact [decision bundle](initial-release-decision-bundle.md). Craig requested an explanation of the shorthand before considering approval; no approval is inferred.

## Proposed Work

### Recorded disposition

Craig approved the explained recommendation on 2026-12-02. The [operative decision](../Authoritative/Identity/initial-profile-and-version-policy.md) activates the exact core mapping and version policy, retains 1.0.0 as the proposed unassigned label, and leaves the fourteen stronger shared guarantees unselected for the initial core. The proposal text below is retained as its reviewed planning record; it does not claim release shipment.


### What the core mapping means

The ten universal obligations are traceable adoption; the documentation ontology; clear domain/rule/state/contract ownership; inward dependencies; explicit external capabilities and composition; understandable invariants/transitions/failures; maintained discoverable local contracts; explicit authority and bounded work; meaningful verification/review with honest evidence; and deliberate evolution.

Seven conditional concerns apply when present: enduring identity, roles/participation, meaningful relationships, consequential history, coordinated state changes, derived representations and reliable publication. A project explains its relevant semantics and can use simple functions, records or modules. The mapping assigns U01–U10 and C01–C07 lookup handles to the existing approved statements. It adds no common model or class hierarchy.

### What the stronger proposals add

| Area | Proposed extra obligations |
| --- | --- |
| Four state guarantees | Demonstrated projection reconstruction; recoverable publication intent; preserved evidence for historical decisions; detailed migration contracts. |
| Four authority guarantees | Formal protected-operation contracts; evidence freshness/revocation promises; detailed delegation/privileged-path controls; retained evidence for consequential operations. |
| Three automation guarantees | Required machine-readable handoffs; reproducible generated-asset/drift controls; formal capacity/assignment/recovery mechanisms. |
| Three engineering mechanisms | Standardized CI/QA evidence/gates; enforced repository-principal isolation; mandatory selected technology conventions. |

These are useful engineering options. The recommendation is to retain comprehensive explanations and permit suitable project-specific stronger contracts while leaving these added shared guarantees unselected for the first core. A claiming project still needs to define and demonstrate its actual promises. The recommendation does not weaken existing core requirements or approve unsafe behavior. Exact scope and review conditions for each proposal are in the decision bundle.

### What the version proposal means

| Change | Proposed classification | Example |
| --- | --- | --- |
| Corrections preserving meaning | Patch, such as 1.0.1 | Repair a link or clarify wording without changing the obligation. |
| Compatible, explicitly opt-in addition | Minor, such as 1.1.0 | Add an optional supplement that leaves existing selected obligations intact. |
| Change invalidating previously conforming covered behavior | Major, such as 2.0.0 | Add a universal obligation, tighten applicability or change a reserved approval boundary. |

Effect controls classification. Independent template/schema versions remain separate, and exact snapshot comparison still matters. A later upstream release does not change a project's pinned adoption automatically. `1.0.0` remains only the proposed first comprehensive label, assigned in a separately authorized release task.

### Actual decision requested

Approve the faithful mapping of the already agreed minimum; approve the stated version/compatibility policy; and keep the fourteen stronger shared guarantees unselected for the initial core while retaining their useful optional guidance. This is a scoped standards decision. Review, source authoring completion, project conformance and publication remain separate facts.

## Sequencing

Explain the choices, finish technical review and trials, then obtain an explicit informed Owner decision against the concrete bundle. Continue independent authorized work while the decision remains open.

## Risks And Unknowns

The scoped recommendation is approved as recorded above. The collection release number remains unassigned; actual integrated review/trial evidence and publication authority retain their own boundaries. Historical proposal wording is not an unresolved current approval request.

## Exit Criteria

The decision can be understood from local plain-language guidance and the exact candidate wording, with effects and remaining authority boundaries visible.

## Related Artifacts

- [Exact decision bundle](initial-release-decision-bundle.md)
- [Core owner](../Authoritative/Identity/core-profile-obligations.md)
- [WP13 execution](wp13-execution.md)
