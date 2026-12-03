---
id: craig-architecture-docs-planning-adoption-and-versioning-candidates
title: Adoption and Versioning Candidates
summary: Present the reserved WP12 choices as a concrete review bundle.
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
- adoption
- candidate
related:
- ../../profiles/core.md
- initial-release-buildout.md
- ../Authoritative/Canon/Adoption/README.md
- ../Authoritative/Identity/initial-profile-and-version-policy.md
supersedes: []
---

# Adoption and Versioning Candidates

## Objective

Obtain the reserved profile and compatibility decisions without inventing publication.

## Inputs

The approved [plan](initial-release-buildout.md), [core](../Authoritative/Identity/core-profile-obligations.md), and [approval policy](../Authoritative/Identity/approval-and-deviation-policy.md).

## Proposed Work

### Recorded disposition

Craig approved the explained recommendation on 2026-12-02. The [operative decision](../Authoritative/Identity/initial-profile-and-version-policy.md) activates the exact core mapping and version policy, retains 1.0.0 as the proposed unassigned label, and leaves the fourteen stronger shared guarantees unselected for the initial core. The proposal text below is retained as its reviewed planning record; it does not claim release shipment.


| Candidate | Recommendation | Effect and boundary |
| --- | --- | --- |
| AD1 — core profile | Approve the exact U01–U10/C01–C07 mapping and native profile lookup shape in [core candidate](../../profiles/core.md). | Retain the approved seventeen statements and applicability. Handles are stable lookup identifiers; corrections must preserve traceability. No stronger guarantees or obligatory stacks. |
| AD2 — collection versions | Use semantic major.minor.patch numbering; propose `1.0.0` for the first comprehensive release once readiness and release authority are satisfied. | Any change that invalidates previously conforming covered behavior, tightens existing applicability or changes reserved approval is breaking/major; compatible opt-in additions can be minor; editorial fixes preserving meaning patch. Effect controls classification. No version is assigned by this proposal. |
| AD3 — initial optional selections | Publish broad guidance and examples while leaving separate stronger guarantee/profile candidates unselected until individually resolved. | The initial core does not acquire G/A/AG/V1/R1/S1 choices by association. Selected supplements bind only their explicit approved meaning and actual project scope. |

Collection versions do not reset independent native metadata/content template versions or schema versions. Upgrades compare exact snapshots and actual downstream effects; pinning does not move automatically. Approval must identify the assessed revision and resolve or explicitly delegate outstanding questions. Activation and publication are separate actions.

## Sequencing

Author and locally verify the candidate, record research-free consumer observations, then present this concrete bundle for architectural review and Craig approval. No independent reviewer is appointed by the author.

## Risks And Unknowns

The scoped recommendation is approved as recorded above. The collection release number remains unassigned; actual integrated review/trial evidence and publication authority retain their own boundaries. Historical proposal wording is not an unresolved current approval request.

## Exit Criteria

Candidate mapping, local resolution, aids, upgrade semantics and actual diagnostic snapshot evidence are reviewable. No activation until the reserved decisions are recorded.

## Related Artifacts

- [Core candidate](../../profiles/core.md)
- [Adoption routes](../Authoritative/Canon/Adoption/README.md)
- [Plan](initial-release-buildout.md)
