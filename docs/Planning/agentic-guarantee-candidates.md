---
id: craig-architecture-docs-planning-agentic-guarantee-candidates
title: Agentic Development Guarantee Candidates
summary: Records stronger schema, materialization, and capacity options without activating
  them.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: draft
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- agentic-development
- decision-candidates
related:
- ../Authoritative/Identity/approval-and-deviation-policy.md
- ../Authoritative/Identity/core-profile-obligations.md
- ../Authoritative/Canon/AgenticDevelopment/contributor-authority.md
- ../Authoritative/Canon/AgenticDevelopment/README.md
supersedes: []
---

# Agentic Development Guarantee Candidates

## Objective

Make additional agentic-development prescriptions concrete for a scoped Owner decision while keeping approved-core guidance practical.

## Inputs

The approved core, approval policy, contributor-authority owner, and the agentic-development increment. This is a draft decision inventory, not active adopter guidance.

## Proposed Work

### Initial shared-scope disposition

The [approved selection/version policy](../Authoritative/Identity/initial-profile-and-version-policy.md) leaves these stronger shared guarantees unselected for the initial core while retaining useful optional explanation and project choices. The proposed additional guarantees below are not adopted. A future shared profile needs its own concrete scope, evidence, compatibility and approval.


| Candidate | Proposed conditional guarantee | Deliberate choice and adoption boundary |
| --- | --- | --- |
| AG1 — Automated workflow contracts | An explicitly adopted automated multi-actor profile uses a governed versioned machine schema for intake, delegation, return, handoff, escalation, and review state, with reference/shape validation. | Decide exact schema, required fields, persistence/resumption semantics, compatible evolution, and failure behavior. Concise inspectable prose remains valid for the approved core. |
| AG2 — Generated runtime assurance | A project selecting generated runtime assets declares source/template/renderer ownership, maintenance strategy, discoverable lineage, and a reproducible generation/drift gate; durable semantic changes originate with their owner. Mixed ownership requires explicit preservation semantics/checks. | Decide mandatory metadata/manifest versus equivalent mapping, exact check/trust boundary, unsupported direct-edit handling, and exception policy. No current guide-wide generator or layout is selected. |
| AG3 — Governed parallel orchestration | A project selecting automated coordination binds coherent planning capacity, eligibility/reserves, actual assignment/claim semantics, integration ownership, and blocked/recovery transitions. | Decide whether a machine artifact, enforced concurrency/leases, heartbeat, queue, or gate controller is needed and who operates it. A capacity snapshot alone never proves live assignment/availability. |

Each candidate needs rationale, scope, alternatives, concrete schema/mechanism where proposed, negative paths, review evidence, compatibility impact, and eligible approval before activation. More detailed provider, verification/finalization, and delivery-gate policies retain WP08–WP10 ownership. These candidates do not approve any pending state or authority candidate.

## Sequencing

Continue compatible explanation and downstream planning/verification authoring. Hold only prescriptions dependent on the unresolved candidates. Review a concrete coherent bundle under the approval policy; plan execution is not approval of these unseen guarantees.

## Risks And Unknowns

Mandatory records and orchestration can make simple adoption unnecessarily costly; insufficient records can defeat safe automation. No universal schema, generator, scheduler, or independent reviewer is appointed by this inventory.

## Exit Criteria

Owner disposition identifies adopted/revised/rejected/deferred candidates and exact scope. Approved text, adopting profiles, runtime bindings, examples, and actual checks are reconciled before claiming those guarantees apply.

## Related Artifacts

- [Approval policy](../Authoritative/Identity/approval-and-deviation-policy.md)
- [Core](../Authoritative/Identity/core-profile-obligations.md)
- [Contributor authority](../Authoritative/Canon/AgenticDevelopment/contributor-authority.md)
- [Agent routes](../Authoritative/Canon/AgenticDevelopment/README.md)
