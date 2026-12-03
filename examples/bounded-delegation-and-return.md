---
id: craig-architecture-examples-bounded-delegation-and-return
title: Bounded Delegation, Partial Return, and Integration
summary: Shows parent accountability, capacity limits, concrete escalation, rework,
  and explicit intake.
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
- agentic-development
- worked-example
related:
- ../docs/Authoritative/Canon/AgenticDevelopment/README.md
- ../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md
- ../templates/agent-work-record.md
supersedes: []
---

# Bounded Delegation, Partial Return, and Integration

## Purpose

Demonstrate portable guidance using a complete locally defined case.

## Scope

A service-request application is adding a filter by request status. For this case, its Owner explicitly authorizes the accountable contributor to delegate bounded analysis/implementation, edit the service/UI/tests/docs, and make local commits. Merge/deployment and new product policy are reserved. Two helper slots are assumed available only for this example. All outcomes below are illustrative reasoning, not an executed task, independent review, runtime trial, or real approval.

## Binding Decisions

### Base and assignments

The accountable contributor owns the assembled filter behavior. Before parallel work, it inspects the request-state model, API, UI, contracts, and existing checks. It establishes a shared contract: supported statuses are open/closed; omitting the filter preserves current results; unsupported status is rejected by the service and displayed as a recoverable UI error. This is the authorized existing policy, not a new policy invented by a delegate.

The project's planning note says four nominal slots, one reserved, three usable. Those three include the accountable contributor and at most two helpers. Actual helper availability must still be established. The contributor invokes helpers only within authorized host capacity; the note alone does not prove two helpers are currently free. If only one is available, the same bounded assignments can run sequentially.

| Assignment | Bounded scope and operations | Required return / exclusions |
| --- | --- | --- |
| Service helper | Implement the established filter contract and focused service tests; edit the service-owned surfaces. | Exact changes/state, valid/invalid/omitted cases, actual checks and gaps. No UI, policy, merge, or deployment changes. |
| UI helper | Consume the established contract; implement selection, clearing, loading/empty/error/populated behavior and focused tests. | Exact changes/state, actual checks, rendered evidence if available. No service-domain or product-policy changes. |
| Accountable contributor | Assemble results, reconcile cross-folder assumptions, inspect actual call path and compatibility. | Assembled verification and truthful handoff to the eligible reviewer/Owner. |

### Partial return and concrete escalation

The UI helper finds a third legacy status, “deferred,” in an old view. It returns its completed open/closed work and the inspected location, stating that deciding whether “deferred” belongs in the new filter exceeds its assignment. It requests a product/domain decision, preserves the partial work, and avoids modifying the API to make the UI fit.

The accountable contributor verifies the observation, presents two concrete options with affected behavior to the Owner, and holds only the dependent third-status change. The service's authorized open/closed work and relevant checks can continue. An unanswered request is unresolved, not permission. In this illustrative case the Owner explicitly confirms open/closed scope and asks for a separate follow-up assessment of legacy status.

### Integration and rework

The service helper reports focused tests passed. The UI helper reports its component test passed and no browser inspection available. The parent inspects both changes and discovers that clearing the selector sends an empty string while the service expects an omitted parameter. Local passes did not prove assembled compatibility.

It returns a concrete corrective finding to the UI helper: omit the parameter on clearing, preserve the supported-status contract, and add a relevant interaction assertion. The helper returns the corrected surface, linked finding response, and actual new check result. The parent reassesses the changed state and assembled request path; it does not reuse the first return as evidence of the fix. Rendered behavior remains an explicit gap until actually observed.

### Handoff and ownership

The parent offers the completed scope, exact artifacts/state, verification and remaining rendered/legacy-status gaps to the eligible reviewer, requesting review of the assembled filter. If the reviewer rejects intake because the artifact/state is missing, the parent remains accountable and repairs the packet. Sending the note does not transfer ownership.

In a second illustrative outcome, the assigned reviewer accepts intake for review responsibility. The parent still owns implementation and rework; the reviewer owns the stated review only. Any transfer of broader outcome ownership would need an eligible explicit handoff identifying that responsibility. Review findings/acceptance and an Owner release decision remain distinct; neither helper's result authorizes merge or deployment.

## Constraints

The example choices bind this case only. Apply the real project assignment, contracts, checks, and authority before taking actions.

## Non-Goals

No required roster, inheritance hierarchy, provider, schema, or runtime. No external message or publication action is authorized.

## Related Artifacts

- [Agent routes](../docs/Authoritative/Canon/AgenticDevelopment/README.md)
- [Authority owner](../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md)
- [Work record aid](../templates/agent-work-record.md)
