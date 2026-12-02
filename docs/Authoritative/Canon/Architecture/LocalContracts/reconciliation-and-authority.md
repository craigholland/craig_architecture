---
id: craig-architecture-local-contract-reconciliation-and-authority
title: Contract Reconciliation and Governing Decisions
summary: Distinguishes implementation facts, inherited rules, unchanged meaning, drift
  repair, and decision authority.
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
- local-contracts
- governance
- core-guidance
related:
- ../../../Identity/core-profile-obligations.md
- ../../../Identity/approval-and-deviation-policy.md
- local-contracts.md
- README.md
- ../../../../../templates/contract-reconciliation.md
- ../../../../../examples/local-contract-reconciliation.md
- ../../../../../examples/multi-boundary-change.md
supersedes: []
---

# Contract Reconciliation and Governing Decisions

## Purpose

Keep each affected section correct as a current contract while preserving the authority behind its rules.

## Scope

Use while changing implementation or local guidance. The [core](../../../Identity/core-profile-obligations.md) requires maintained contracts and deliberate evolution; the [approval policy](../../../Identity/approval-and-deviation-policy.md) owns governing changes and deviations.

## Binding Decisions

### Classify the effect before editing

| Change or finding | Appropriate treatment |
| --- | --- |
| Implementation stays within accurate existing meaning | Read the affected contract; keep it unchanged if it remains correct. Record the relevant review/evidence in the normal handoff surface. |
| A command/export/path/responsibility description changed | Reconcile the affected current facts and consumers with the implementation. |
| An implementation violates an existing invariant | Repair it within authorized scope or surface the specific gap/decision. Do not edit the contract merely to make the violation appear permitted. |
| A permitted project choice or stronger compatible local constraint is selected | Apply the project's governance and binding; no upstream deviation is implied merely by different technology or model names. |
| An inherited requirement would be weakened or a new shared obligation added | Route the actual meaning change to its governing decision-maker. A contract's local scope does not provide that authority. |

### Reconcile whole affected sections

Read the whole section before editing it. Rewrite, merge, relocate, or remove stale statements so the section describes current truth. An appended task-completion bullet or refreshed date does not make the surrounding text accurate.

Purpose describes current responsibility. Dependency/rule sections describe current boundaries. Public surfaces and a selective file index describe implementation and intended consumers. Cross-folder contracts describe concrete assumptions between owners. Verification describes actual applicable checks. Known gaps describes unresolved limitations, accepted simplifications, and pending decisions; move completed history to planning, review, release, or version history.

Update the metadata and references deliberately when their meaning changes. Distinguish an authoritative rule from an exploratory suggestion or plan. Changing lifecycle/class or copying a template cannot adopt an unresolved requirement.

### Follow the public change through consumers

Inspect both sides of a changed public contract: caller/implementation wiring, data meaning, failure behavior, freshness, and relevant composition. Reconcile each affected owner or the coherent parent that covers them. Renaming a port without updating an adapter, or recording a stale check command, leaves the assembled contract inconsistent.

An unchanged invariant can still need new checks when a new path might violate it. Conversely, a source edit need not force prose churn if the contract already accurately covers it. Explain the real review outcome rather than manufacturing a meaningless non-metadata edit for a freshness heuristic.

### Bound unresolved work

State a concrete gap, its owner, and what dependent work or conformance claim it affects. A project-owner deviation accepts a local departure under its governance; it does not redefine the shared requirement. Continue independent authorized work. The [reconciliation aid](../../../../../templates/contract-reconciliation.md) can keep this decision small and inspectable.

## Constraints

Evidence of checking is distinct from semantic review, approval, and publication authority. The governing rule's owner decides changes to meaning; tool output or a filename cannot waive it.

## Non-Goals

No edit on every source change, per-file approval ceremony, append-only changelog, or automatic deviation acceptance is prescribed.

## Related Artifacts

- [Task routes](README.md)
- [Reconciliation cases](../../../../../examples/local-contract-reconciliation.md)
- [Cross-boundary walkthrough](../../../../../examples/multi-boundary-change.md)
- [Approval policy](../../../Identity/approval-and-deviation-policy.md)
