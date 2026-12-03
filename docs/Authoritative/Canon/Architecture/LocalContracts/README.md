---
id: craig-architecture-local-contract-navigation
title: Local AI Contract Guidance
summary: Routes discovery, reconciliation, verification, and automation choices without
  imposing boilerplate per folder.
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
- scope-and-discovery.md
- reconciliation-and-authority.md
- verification-and-trust.md
- adoption-and-automation.md
- ../../../../../templates/contract-reconciliation.md
- ../../../../../examples/local-contract-subtree.md
- ../../../../../examples/local-contract-reconciliation.md
supersedes: []
---

# Local AI Contract Guidance

## Purpose

Make `__ai__.md` guidance easy to find, act on, keep current, and assess honestly.

## Scope

Practical explanations of the approved [core](../../../Identity/core-profile-obligations.md) and [approval policy](../../../Identity/approval-and-deviation-policy.md). Those decisions own adopter obligations and authority. A parent contract can cover a coherent subtree; no contract per directory or common automation engine is required.

## Binding Decisions

### Start with the relevant route

| Task | Read | Useful outcome |
| --- | --- | --- |
| Start or resume a change | [Scope and discovery](scope-and-discovery.md), governing project entry and affected contracts. | Find coverage, rule owners, relevant neighbors, and actual implementation. |
| Decide whether a contract needs an edit | [Reconciliation and authority](reconciliation-and-authority.md), [decision aid](../../../../../templates/contract-reconciliation.md). | Distinguish unchanged meaning, current-fact reconciliation, and a governing decision. |
| Author a contract | [Contract semantics](local-contracts.md), [authoring aid](../../../../../templates/local-contract.md), project ontology binding. | Supply real responsibilities, boundaries, public surfaces, gaps, and checks. |
| Interpret checks or a freshness stamp | [Verification and trust](verification-and-trust.md). | Know what ran, on which inputs, and what remains unproved. |
| Adopt or automate the mechanism | [Adoption and automation](adoption-and-automation.md). | Choose proportionate coverage and compatible validation with explicit execution/write authority. |
| See a small governed ownership tree | [Subtree walkthrough](../../../../../examples/local-contract-subtree.md). | Follow a self-contained counting example's parent coverage and optional adapter refinement; commands remain illustrative until run. |
| Repair drift without weakening a rule | [Reconciliation cases](../../../../../examples/local-contract-reconciliation.md), [cross-boundary change](../../../../../examples/multi-boundary-change.md). | Preserve invariants and reconcile every affected assumption. |

### A short working loop

1. Find governing scope and read the applicable parent/child contracts once.
2. Inspect the actual implementation and consumers needed for the task.
3. Make the authorized change while preserving inherited rules.
4. Reconcile affected sections, or record that reviewed meaning remains accurate.
5. Run applicable checks and hand off actual evidence, limits, and unresolved decisions.

Small changes can have small reading sets. Follow links to a rule's owner rather than duplicating its full text in every contract. A local contract is an operational guide to an area, not a substitute for all domain, repository, or approval decisions.

## Constraints

Document class/status, timestamps, a recent edit, or a green check cannot grant authority or prove semantic correctness. Embedded commands still need the applicable execution authorization. Proposed automation is not installed merely because an example describes it.

## Non-Goals

No mandatory CI provider, timestamp bot, branch ladder, per-change prose edit, machine schema for every project, or exhaustive file inventory is prescribed.

## Related Artifacts

- [Core obligations](../../../Identity/core-profile-obligations.md)
- [Contract semantics](local-contracts.md)
- [Contributor authority](../../AgenticDevelopment/contributor-authority.md)
- [All task routes](../../../../README.md)
