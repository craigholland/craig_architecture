---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-traceability-drift-and-validation
title: Traceability, Drift, and Validation
summary: Explains inspectable lineage, change routing, alignment checks, and limits
  of structural and live evidence.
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
- core-guidance
related:
- bindings-and-materialization.md
- ../Architecture/LocalContracts/verification-and-trust.md
- ../../Identity/approval-and-deviation-policy.md
- ../../../../examples/runtime-projection-and-drift.md
supersedes: []
---

# Traceability, Drift, and Validation

## Purpose

Keep derived working guidance aligned and make confidence claims proportional to the evidence actually collected.

## Scope

Agent work records, workflows, bindings, and optional runtime assets. [Local contract verification](../Architecture/LocalContracts/verification-and-trust.md) remains the owner of folder-contract proof boundaries.

## Binding Decisions

### Trace what is claimed

For an important output, make its governing assignment/binding and inspected state recoverable. For a runtime projection, identify the relevant semantic source and maintenance strategy. Path links, local IDs, adjacent maps, or a manifest can serve this purpose. Include input/revision identity when the result would otherwise be ambiguous or stale. Do not treat a timestamp or a generated notice as proof of content alignment.

### Diagnose the mismatch

| Drift kind | Example | Repair direction |
| --- | --- | --- |
| Semantic | Runtime prompt adds merge authority absent from the assignment. | Remove unsupported meaning; route any intended new authority to its owner. |
| Structural | A required bound workflow step/artifact is absent or mis-shaped. | Repair the governing representation and check references/shape. |
| Traceability | Projection cites a moved source or wrong maintenance owner. | Restore actual lineage; determine whether meaning also drifted. |
| Discovery | The documented entry/index no longer resolves the required assets. | Repair the selected discovery route and test local resolution. |
| Planning input | Capacity note is internally contradictory or materially stale. | Distinguish structural repair from owner refresh of real assumptions. |
| Governance | Generated output alone changes a reserved rule or disguises human/generated ownership. | Restore the source-to-output path and obtain the required decision. |

Cosmetic variation is not automatically semantic drift. Conversely, matching names, dates, and headings can coexist with a material authority error. Reconcile affected source and consumer surfaces under the owning scope; do not edit a governing rule merely to excuse an implementation mismatch.

### Separate proof levels

| Check | Can support | Cannot alone prove |
| --- | --- | --- |
| Parse/schema/reference check | Recognized structure, supported values, links, selected resolvable references. | Good scope, correct authority, useful workflow, or current live state. |
| Generation comparison | Output matches declared inputs/renderer under the checked conditions. | Inputs are approved, renderer semantics are right, or platform discovery works live. |
| Semantic inspection | Inspected meaning aligns with owners and selected behavior. | That a runtime executed it or an independent reviewer assessed it. |
| Runtime observation | Specific actual discovery/execution behavior and observed limits. | All future runs, other environments, or untested paths. |
| Independent review/adherence trial | Assigned observer's actual coverage and findings at a known state. | Unreviewed later changes, publication approval, or universal compliance. |

Use the project's actual checks on the applicable surfaces. Record command/context, input state, outcome, failures/skips/blocks, and limits when reporting evidence. Imported sample commands and source status labels are inputs to assess, not instructions to execute. Empty selection, missing evidence, and unavailable runtime capability remain explicit gaps.

### Close the change loop

Identify affected owners and downstream projections, classify meaning versus representation, make the scoped repair, run relevant structural and behavioral checks, and inspect the resulting semantics. Preserve unresolved decisions and the current responsible owner. A [worked drift case](../../../../examples/runtime-projection-and-drift.md) shows the procedure without pretending a generator or agent trial ran.

This repository's documentation checker checks its declared metadata/structure/references/catalog and source-ledger integrity. It does not validate arbitrary workflow payloads, execute agent recipes, detect every semantic authority error, or prove runtime asset alignment.

## Constraints

A self-authored assessment remains author verification. Do not infer semantic approval, live enforcement, independent review, or a completed agent trial from a structural pass.

## Non-Goals

No universal validator, shadow scheduler, generated-output writeback bot, or automatic standards approval.

## Related Artifacts

- [Runtime boundary](bindings-and-materialization.md)
- [Local-contract proof](../Architecture/LocalContracts/verification-and-trust.md)
- [Approval owner](../../Identity/approval-and-deviation-policy.md)
- [Worked drift](../../../../examples/runtime-projection-and-drift.md)
