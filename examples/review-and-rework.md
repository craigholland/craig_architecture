---
id: craig-architecture-examples-review-and-rework
title: A Worked Review and Rework Record
summary: Follow two criteria, one rework finding, and stale evidence to a bounded disposition.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [worked-example, verification, rework]
related:
- ../templates/review-record.md
- single-contributor-workflow.md
- ../docs/Authoritative/Canon/Verification/independent-review-and-findings.md
supersedes: []
---

# A Worked Review and Rework Record

## Purpose

Show how a reviewer can close a behavior finding without treating stale render evidence as current or approving work outside the review.

## Scope

Illustrative continuation of the [availability-screen task](single-contributor-workflow.md). `R1` and `R2` are fictional revision labels. The evidence consists of the stated example inputs and branch observations below; no command, preview, independent review or publication was executed.

## Binding Decisions

### Subject, criteria and evidence

Use the [review aid](../templates/review-record.md) with the actual producer, reviewer assignment and checked state. Here the producer returns the availability state mapping at `R1`. A hypothetical separately assigned reviewer inspects only the empty and error branches. The project's preview requirement includes both branches at the current revision.

| Criterion | Illustrative evidence at R1 | Illustrative evidence at R2 |
| --- | --- | --- |
| A successful response with zero slots shows “No slots available” and the existing refresh action. | Inspection of the success-with-empty branch shows the required label and refresh. An R1 preview description covers the empty state only. | The R2 branch still maps success with zero slots to the same label and refresh. No R2 render evidence is available. |
| A failed fetch remains an error; it is not shown as an empty schedule. | Both an unsuccessful result and an empty slot array reach the same empty branch. This is the basis of finding F1. | An explicit unsuccessful-result path selects the existing error view before slot count is examined. The two input traces now terminate at different branches. |

### Finding and rework

- **F1, error mistaken for an empty result:** the R1 mapping could hide a service failure from someone trying to book. Severity is material to this feature; confidence in the branch mapping is high from the stated trace, but its rendered impact is unverified.
- **Producer disposition:** accepted; separated the failure branch at R2 and returned the two source traces. The R1 preview description remains tied to R1 and did not cover the error branch.
- **Reviewer disposition:** closed for inspected branch behavior at R2 only. The producer owns regenerating current empty/error previews and recording their exact state and results; the reviewer reassesses the visual criterion on that evidence. Loading/populated rendering remains outside this review.
- **Bounded outcome:** behavior finding addressed in the illustrated review; visual acceptance remains pending. Return that gap to the task owner. This does not authorize integration or deployment, or certify unrelated screen behavior.

## Constraints

Use the actual checked state, observed results and eligible reviewer in real work. A hypothetical disposition cannot establish an executed check or independence. Earlier evidence is not automatically reusable after the behavior it covers changes.

## Non-Goals

No mandatory evidence schema, branch ladder, automation, hosted provider or new approval step.

## Related Artifacts

- [Review record aid](../templates/review-record.md)
- [Independent review and findings](../docs/Authoritative/Canon/Verification/independent-review-and-findings.md)
- [Evidence and freshness](../docs/Authoritative/Canon/Verification/evidence-and-freshness.md)
