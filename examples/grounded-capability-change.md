---
id: craig-architecture-examples-grounded-capability-change
title: Grounded Capability Change from Intent to Handoff
summary: Demonstrates relevant discovery, a resolved policy question, architecture
  choices, executable tasks, and assembled assessment.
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
- planning
- worked-example
related:
- ../docs/Authoritative/Canon/Planning/README.md
- ../templates/architecture-discovery.md
- ../templates/bounded-task-plan.md
- ../templates/agent-work-record.md
supersedes: []
---

# Grounded Capability Change from Intent to Handoff

## Purpose

Show a complete bounded planning path that a single contributor can follow using locally supplied assumptions and evidence.

## Scope

A fictional equipment-reservation desk adds patron cancellation to an existing reservation flow. The baseline, project policy, illustrative inspection findings, and proposed behavior below define the whole case. No actual application files, tests, approval, independent review, rendered observation, or worker execution are claimed.

## Binding Decisions

### Baseline and explicit assignment

The project already has queued, collected, and cancelled reservation states. Its domain policy permits the owning patron to cancel a queued reservation and rejects collected reservations. An unknown reservation and another patron's reservation return the same not-available result, with no state mutation. Its repository exposes loading and saving one reservation; its application entry supplies an authenticated patron identity. An outer adapter persists the state. The screen currently displays queued/collected reservations but has no cancellation action. Its existing failure path preserves the displayed state, shows a recoverable error, and permits retry. The new successful action displays the returned cancelled state as “Cancelled.” There is no external refund, inventory transaction, or outgoing message in this case.

For this example, the project Owner authorizes planning and local implementation/tests/docs for cancellation through existing boundaries. One contributor carries planning, production, and integration responsibility sequentially. Publication and final product acceptance remain with the Owner. No delegation or independent reviewer is appointed. The project uses one task note and its existing root/domain/application/adapter/UI contract coverage; it selects no release/epic scaffold, role registry, branch ladder, or machine packet.

### Intake and one real question

Outcome: a patron can cancel their own queued reservation and see the current result. Non-goals: policy redesign, storage schema changes, refund/reallocation, new identity services, and cancelling collected reservations.

Discovery finds an unresolved behavior choice: should a repeated cancellation return success or a conflict? The planner presents the existing domain state, a proposed repeat-safe result, and its API/UI implications. The illustrative Owner decision is: an already cancelled reservation owned by the patron returns its current cancelled result without another state write. This is a local project decision, not a universal consistency prescription. Dependent response behavior waits for the answer; inspecting current consumers and test setup can proceed independently. Record the decision in the task note before assigning that behavior.

### Objective-specific discovery and assessment

Search terms: reservation, pickup, queued, collected, cancel, patron, status, save, and screen actions. Begin with the relevant contracts and trace actual callers/configuration/tests in this illustrative tree. Names below are fixture surface descriptions, not links to missing repository files.

| Inspected surface | Finding and why it matters | Change direction |
| --- | --- | --- |
| Domain reservation policy and domain contract | Queued cancellation and collected rejection already belong here; public result currently lacks the clarified repeat result. | Extend the existing result contract; preserve domain ownership. |
| Application reservation service and repository interface | Existing authenticated identity and load/save path can host the action. | Add the bounded use-case entry; no new identity service or repository abstraction. |
| Persistence adapter and composition root | Existing state storage and adapter selection already support cancelled state. | Inspect/reuse; no migration or new state store planned. |
| Transport mapping and client API wrapper | Existing result translation can express success, denied/not-found under current disclosure policy, and invalid transition. | Extend that mapping and client call; keep transport details outside domain reasoning. |
| Reservation screen/component and UI contract | Existing action/refresh path handles progress and errors. | Add cancellation to queued items and refresh displayed state from the response. |
| Domain/application/adapter/UI tests and test configuration | Focused checks exist for transitions, persistence failure, API mapping, and screen actions. | Add relevant cancellation cases through those actual check entry points. |
| Existing assignments and root/child contracts | No competing assignment in this case; parent contract coverage is coherent. | Reconcile affected public surfaces, behavior, and verification sections. |

Exclude schema migration because cancelled state and storage already exist; exclude refund/inventory/publication because the assigned outcome has no such effect; exclude identity-provider changes because the established actor context is reused. These exclusions would need reassessment if actual discovery contradicted the baseline.

Applicable guide implications: [boundaries](../docs/Authoritative/Canon/Architecture/boundaries-and-composition.md) keep policy inside and transport outside; [components/contracts](../docs/Authoritative/Canon/Architecture/components-and-contracts.md) make the existing repository consumer/composition explicit; [authority](../docs/Authoritative/Canon/IdentityAndAuthority/authority-boundaries.md) distinguishes product actor policy from contributor permission; [local-contract reconciliation](../docs/Authoritative/Canon/Architecture/LocalContracts/reconciliation-and-authority.md) preserves governing rules while updating facts.

Assessment: the inspected scope supports a bounded implementation after the repeat-result decision. Reuse the existing policy, identity context, repository and action component. Extend application/transport/UI surfaces. No new service, status cache, schema, generator, or layer is justified. Avoid a UI-owned second cancellation policy or independent cancelled-state store. Leave the persistence/composition owner unchanged unless inspection reveals a real mismatch. Private helper names remain worker choices.

### Coherent sequence and task contract

The contributor uses one task with three internal slices; these are not three required branches or separate agents. It could split actual execution if size or ownership later warrants it.

| Slice | Owned work and preserved contracts | Dependency / proof |
| --- | --- | --- |
| A — Establish behavior/result | Extend the existing domain/application cancellation result and use case using current identity/repository contracts; add focused allowed/rejected/repeated cases. | Requires the Owner's repeat-result decision and current public contracts. |
| B — Connect boundaries and UI | Extend outer transport/client mapping and queued-item action using the agreed result. Reuse existing persistence and composition. | A's result contract must be established. Verify loading/error/state refresh and relevant adapter translation. |
| C — Assemble and return | Inspect the actual patron-to-policy-to-save-to-screen path; reconcile contracts; assess full acceptance; return evidence/gaps to Owner. | Requires assembled A+B surfaces, not only two local pass reports. |

Expected surface family: the existing reservation policy/result, application service, transport mapping/client call, UI action, relevant tests, and their current contracts. Excluded: identity provider, storage schema, unrelated screens, new state stores, broad cleanup, merge/deployment. One contributor means sequential execution; nominal unused slots do not justify automatic fan-out.

### Acceptance and negative paths

| Case | Required local behavior / proof need |
| --- | --- |
| Owning patron, queued reservation | Domain allows transition; application saves through the existing repository; returned state drives the UI's cancelled presentation. |
| Another patron or unknown reservation | Return the same not-available result under the stated local policy, with no state mutation. Test the actual application boundary as well as domain state. |
| Collected reservation | Reject cancellation and preserve state; UI presents the established error path. |
| Repeated cancellation by owner | Return cancelled result with no additional state write under the explicit local decision. |
| Persistence failure | No success response/presentation is claimed; show the established recoverable failure path. |
| Consumer passes an incompatible result/status | Contract/translation tests or assembled inspection expose the mismatch; a local component pass alone is insufficient. |

The task locates actual project test definitions, environment/setup, and supported invocation before advertising commands. This example ships no executable project and therefore supplies no purported runnable application command. Record actual command/context/results when implemented. Render the affected UI states if making a visual/interaction claim; if rendering is unavailable, keep that evidence gap explicit.

Start check: confirm the same policy/actor/storage/result assumptions, absence of conflicting assigned edits, relevant check setup, and Owner return target. Stop the affected path if collected-state policy differs, identity context is missing, another task owns the shared result, a storage/authority redesign is needed, or required evidence cannot be collected. Bring back the specific finding and proposed next action rather than widen the assignment.

### Illustrative assembled failure and repair

Suppose slice A's local tests pass and slice B's mocked UI test passes, but assembled inspection shows the UI expects `canceled` while the actual public result uses `cancelled`. The mock hid the mismatch; the real response leaves the queued action visible instead of showing the returned state. Preserve the agreed contract, correct the outer mapping within scope, add relevant contract/interaction coverage, and refresh affected assembled checks. The original pass reports do not prove the repaired state.

Review the changed contract sections: update the application export, transport/UI result description, file index if needed, and relevant verification; retain unchanged dependency/authority rules. The persistence contract can remain unchanged after review when its meaning still matches. Keep any unavailable rendered evidence as an unresolved gap, not a fabricated screenshot pass or a completed-task bullet in Known Gaps.

### Handoff that can be resumed

An illustrative return identifies the actual changed artifacts/current revision, completed A/B/C scope, the clarified repeat-result decision, allowed/rejected/failure acceptance trace, actual checks and any omissions, the repaired integration finding and refreshed evidence, contracts reviewed/changed, and the requested Owner acceptance action. If rendering is still unavailable, say the behavior is ready for the stated review scope with that unresolved evidence need; do not claim complete visual acceptance.

This document itself contains expected/illustrative outcomes, so it cannot serve as that executed return. In real work the contributor supplies observed evidence. A sent return does not prove accepted intake, independent QA, merge, or publication. When the Owner actually accepts the stated scope, record that scope and any remaining gap decision; silence does not accept it.

## Constraints

The local policy and workflow choices bind this fictional case only. They illustrate how to apply approved guide meaning; actual project requirements, authority, behavior and verification must be inspected. The worked outcome is not an agent trial.

## Non-Goals

No required reservation model, status enum, role hierarchy, concurrency/delivery guarantee, toolchain, branch strategy, or provider action.

## Related Artifacts

- [Planning routes](../docs/Authoritative/Canon/Planning/README.md)
- [Discovery aid](../templates/architecture-discovery.md)
- [Task aid](../templates/bounded-task-plan.md)
- [Return aid](../templates/agent-work-record.md)
