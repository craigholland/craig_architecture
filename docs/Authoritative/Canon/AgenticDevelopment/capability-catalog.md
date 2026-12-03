---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-capability-catalog
title: Reusable Capability Catalog
summary: Defines selectable development capabilities with inputs, useful outputs,
  and evidence boundaries.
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
- agentic-development
- core-guidance
related:
- composition-and-capabilities.md
- role-and-specialist-catalog.md
- traceability-drift-and-validation.md
- ../Architecture/README.md
supersedes: []
---

# Reusable Capability Catalog

## Purpose

Make capability selection concrete without requiring a shared toolchain or importing provider instructions.

## Scope

Portable capability meanings. Technology names below identify optional ecosystem scope, not installation instructions or current API guarantees. Detailed stack mechanisms belong in an adopted supplement and local project contract.

## Binding Decisions

### Architecture, planning, and change

| Capability | Inputs and working focus | Useful output / evidence |
| --- | --- | --- |
| Boundary/dependency analysis | Actual components, contracts, and call paths; inspect ownership and inward source direction. | Specific coupling/translation findings and proportionate remedies linked to inspected surfaces. |
| Responsibility/substitution analysis | Collaborators, interfaces, and behavior; examine cohesion, substitution, and dependency inversion. | Focused design findings rather than rules derived from class counts. |
| Engineering architecture discovery | Objective plus actual docs, code, configuration, tests, and generated surfaces; trace terms to owners and seams. | Inspected/excluded surface inventory, confidence, reuse/mutation/extension choices, integration owner, and unresolved decisions. |
| Planning/decomposition | Grounded architecture assessment and acceptance; shape bounded dependencies and next work. | Scope/sequence, technical guidance, proof surfaces, and unresolved questions; no assumed permission to execute. |
| Composition/integration planning | Separate contributions and shared contracts; identify blocking base, assembly order, and conflicts. | Accountable integration and assembled verification plan. |
| Change management | Existing behavior, owners, consumers, and risk; select bounded evolution and recovery. | Change rationale, drift-sensitive inventory, sequencing, and checks. |

### Implementation and experience

| Capability | Inputs and working focus | Useful output / evidence |
| --- | --- | --- |
| Language authoring, including Python | Local style, contracts, runtime assumptions, and bounded behavior. | Focused implementation, rationale, and relevant behavior verification. |
| Debugging, including Python | Reproduction, actual state/logs, and expected behavior; isolate causes and confidence. | Reproduction, inspected path, root-cause evidence, and bounded fix direction. |
| Testing, including Python | Changed invariants, failure paths, fixtures, and environment. | Relevant observed outcomes and gaps; neither a blanket quality claim nor independent review. |
| Typed frontend engineering, including TypeScript | API/domain contracts, view state, and module boundaries. | Explicit types/translations and changed behavior evidence without conflating static types with runtime validation. |
| Component UI authoring, including React | Approved flows and state ownership; cover loading, empty, error, and success interactions. | Focused components/hooks/routes and relevant interaction/render evidence. |
| Responsive CSS/interface design | Existing design language and target states/viewports. | Coherent layout, hierarchy, focus/interaction states, and rendered viewport observations. |
| Browser visual/UX assessment | Actual running/inspectable UI and relevant scenarios. | Named states/viewports, screenshots or inspection records, actionable findings, and unexamined areas. |
| Frontend development/build tooling, including Vite | Bound scripts, environment/configuration, and build/test/preview needs. | Scoped tooling change and actual command observations in the declared environment. |
| Utility styling, including Tailwind | An explicitly adopted utility styling system, tokens, and component conventions. | Focused styling changes and rendered evidence; no unnecessary styling-system migration. |
| Desktop shell integration, including Tauri | Declared web/native bridge, permissions, platform, and packaging assumptions. | Bounded bridge/configuration changes with trust-boundary and platform limitations visible. |

### Review, delivery, and recovery

| Capability | Inputs and working focus | Useful output / evidence |
| --- | --- | --- |
| Findings analysis | Changed scope and cited evidence; distinguish observation, severity, confidence, and impact. | Reproducible finding or explicit assessed no-finding rationale, plus next action. |
| Rework/remediation | Returned findings and prior handoff; correct or explain each disposition. | Linked corrective changes, refreshed evidence, defended/deferred items and their authority. |
| History/branch handling | Actual revision, working tree, target, and permitted operations. | Reviewable commits or bounded conflict resolution, with operation scope explicit. |
| Provider review/handoff, including GitHub | Known change/review surface, recipient, and actual operation authority. | Findings/responses and truthful handoff state; a prepared packet is distinct from a sent review or merged change. |
| CI/pipeline operations | Declared pipeline, runtime results, and credentials/effects scope. | Failure interpretation, bounded remediation, and readiness impact. |
| CI evidence execution | Selected check inputs, environment, and evidence contract. | Actual check inventory/results, revision/input identity, failures/skips/blocks, and proof limits. Deterministic machine evidence requires an explicitly adopted schema and digest basis. |
| Operational readiness | Required outcomes, gates, authority, and current evidence. | Proceed/hold recommendation with missing evidence and decisions; a recommendation is not publication approval. |
| Recovery triage | Broken/ambiguous state and prior records. | Cause categories, preserved partial work, bounded restoration or escalation, and re-entry action. |

### Diagnose, recover and rework

- **Reproduce before attributing cause.** Pin the failing revision, input, command and environment; retain the first failure. Compare the smallest discriminating observation against code, data, environment and contract drift. Separate what happened from what you infer. Severity is impact if a finding is true; confidence is how strongly the evidence supports it. Low confidence warrants a focused check, not an invented pass or dismissal.
- **Choose the recovery action.** Retry only a transient operation with known or reconciled effects under its repeat contract. Roll back only to a known acceptable state with authority and a verified restore path; rollback is not proof that an external effect was undone. Hold affected work if state, evidence or authority is uncertain. Repair a diagnosed cause within scope, or escalate a reserved decision with the blocked invariant, evidence and fallback. A permitted manual or read-only fallback can preserve progress but cannot claim the original operation succeeded.
- **Return each reviewed finding.** Tie it to the checked subject, expected and observed behavior, impact and confidence. The producer fixes with refreshed evidence, demonstrates why it does not reproduce, or asks the eligible owner to defer it. The reviewer assesses the evidence at the revised subject and records disposition and remaining gaps. See the [worked review record](../../../../examples/review-and-rework.md); use the [assembled handoff aid](../../../../templates/agent-work-record.md) for the actual return.

### Apply a capability

For the chosen row, bind actual inputs, method, expected result, and meaningful verification in the assignment or relevant skill definition. The [composition guide](composition-and-capabilities.md) supplies the reusable contract concerns. Do not load or formalize the entire catalog for one change. A project may add capabilities, combine techniques, or use another language while preserving responsibility and authority distinctions.

## Constraints

Catalog entries preserve capability breadth, not complete technology standards or executable host skills. Validate actual tools, versions, prerequisites, and commands in the project before claiming results.

## Non-Goals

No required language, framework, browser/provider integration, skill registry, evidence schema, or package installation.

## Related Artifacts

- [Composition](composition-and-capabilities.md)
- [Role patterns](role-and-specialist-catalog.md)
- [Validation](traceability-drift-and-validation.md)
- [Architecture routes](../Architecture/README.md)
