---
id: craig-architecture-docs-authoritative-canon-verification-readme
title: Verification and Review Routes
summary: Routes changed behavior through checks, substantive review, evidence and
  eligible decisions.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- verification
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- ../Planning/assembled-review-and-handoff.md
- ../../../../templates/review-record.md
- ../CI/README.md
supersedes: []
---

# Verification and Review Routes

## Purpose

Routes changed behavior through checks, substantive review, evidence and eligible decisions.

## Scope

Use this route when deciding what a check or review establishes about a changed behavior, or whether a later revision makes that evidence stale. Match the proof to the actual acceptance criterion.

## Binding Decisions

| Need | Read | Result |
| --- | --- | --- |
| Choose meaningful checks | [Scope/negative paths](scope-and-negative-paths.md), affected contract | Behavior and failure evidence tied to actual risk. |
| Review a delivered change | [Independent review/findings](independent-review-and-findings.md), [assembled planning handoff](../Planning/assembled-review-and-handoff.md) | Scope, inspected behavior, findings and unexamined areas. |
| Assess a user-visible claim | [Visual/product review](visual-product-review.md) | Actual states, viewports, interactions and gaps. |
| Decide whether old evidence still applies | [Evidence/freshness](evidence-and-freshness.md) | Checked state, later delta and justified refresh. |
| Evaluate a gate or risk disposition | [Gate and risk boundaries](gate-and-risk-disposition.md) | Known criteria, evidence sufficiency, open decisions and eligible executor. |
| Run a repeatable check profile | [CI routes](../CI/README.md) | Selected commands, context, outcomes and trust limits. |

The [core](../../Identity/core-profile-obligations.md) owns meaningful verification and review. Use its minimum path: identify changed behavior and constraints, run appropriate actual checks, assess the assembled result, and report checked state, failures, omissions and risks. A concise note can suffice. Independent review is claimed only when it actually occurred under an eligible assignment.

The [review aid](../../../../templates/review-record.md), [worked review and rework record](../../../../examples/review-and-rework.md), and [example evidence packet](../../../../examples/verification-packet.md) help structure larger work. The packet's local schemas govern the example only. Detailed automated evidence profiles require explicit selection; they are not a prerequisite for every project.

## Constraints

Keep producer checks, independent review, and eligible risk disposition separate. A review pass is not [authority to publish or operate](../RepoManagement/operation-authority.md); recheck the evidence if the reviewed subject changes.

## Non-Goals

No mandated evidence packet or provider, and no approval produced merely by a checker.

## Related Artifacts

- [Core](../../Identity/core-profile-obligations.md)
- [Planning handoff](../Planning/assembled-review-and-handoff.md)
- [Review aid](../../../../templates/review-record.md)
- [CI routes](../CI/README.md)
