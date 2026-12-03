---
id: craig-architecture-docs-authoritative-canon-adoption-decisions-and-deviations
title: Local Decisions, Deviations, and Gaps
summary: Route downstream decisions to the correct authority with proportionate records.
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
- adoption
- navigation
related:
- README.md
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../../../../templates/deviation-record.md
supersedes: []
---

# Local Decisions, Deviations, and Gaps

## Purpose

Route downstream decisions to the correct authority with proportionate records.

## Scope

Application guidance under the approved [core obligations](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). These decisions retain requirement ownership. The approved selection/version policy governs core activation and compatibility; release assignment and publication remain separately scoped.

## Binding Decisions

The [approval policy](../../Identity/approval-and-deviation-policy.md) owns these distinctions:

| Situation | Action and claim |
| --- | --- |
| Permitted implementation choice | Project decides; record the binding where useful. No upstream exception is needed. |
| Stronger local rule | Project governance adopts it while preserving adopted requirements. |
| Departure from an applicable requirement | Project owner decides after appropriate technical review; keep a scoped deviation and its consequences. Upstream meaning is unchanged. |
| Unmet core obligation | Record an adoption/migration gap. Local acceptance cannot establish core conformance. |
| Change to the shared standard or general exception | Route the concrete affected revision through upstream review and reserved approval. |

The [deviation aid](../../../../templates/deviation-record.md) supplies the policy's record fields. Use planning while proposed, reviews for findings and authoritative only for an actual adopted decision. Preserve the decision-maker, review, exact requirement/version, scope, alternatives, consequences, safeguards, claim impact and review trigger or bounded exit. Do not turn an accepted risk into an upstream waiver.

Reconsider deviations and gaps when requirements, scope or assumptions change. Routine compatible work continues under existing authorization. Keep a material unresolved question visible without requiring Craig to relay ordinary downstream decisions.

## Constraints

Use the exact adopted revision and actual scope. A catalog, example, passing checker, or draft profile does not establish approval or conformance.

## Non-Goals

No mandatory language, model hierarchy, framework, provider, document-per-directory layout, or adoption of every catalog entry.

## Related Artifacts

- [Adoption routes](README.md)
- [Core obligations](../../Identity/core-profile-obligations.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
