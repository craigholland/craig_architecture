---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-role-and-specialist-catalog
title: Role and Specialist Patterns
summary: Preserves selectable accountability and specialist patterns including frontend
  experience and visual review.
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
- composition-and-capabilities.md
- capability-catalog.md
- contributor-authority.md
- delegation-handoff-and-escalation.md
supersedes: []
---

# Role and Specialist Patterns

## Purpose

Offer concrete responsibility patterns from which a project can select a small coherent set.

## Scope

A descriptive catalog. Selection, combination, assignment, independence, and privileges belong to the adopting project and actual task authority.

## Binding Decisions

### Role patterns

| Pattern | Typical accountability/output | Boundary to make explicit |
| --- | --- | --- |
| Planning and decomposition | Technically grounded scope, dependencies, acceptance, integration owner, and bounded next work. | Planning authorship does not authorize implementation, standards change, or publication. |
| Backend engineering | Domain/application behavior, API contracts, architecture fit, and focused verification. | Backend ownership does not imply final review acceptance or repository operations. |
| Frontend/product experience | User-facing implementation, component/state/styling boundaries, interaction clarity, responsive/accessibility behavior, and rendered evidence. | Product policy, pricing, privacy, backend truth, final acceptance, and deployment need their own authority. |
| Technical documentation | Accurate guides, onboarding, current behavior, and operational explanation. | Explanation does not substitute for implementation truth or an acceptance decision. |
| User acceptance | Scenario walkthroughs and evidence about intended user outcomes and evaluator-facing gaps. | A walkthrough does not replace technical, security, or accessibility assessment. |
| Quality assurance | Changed-scope inspection, negative-path/invariant analysis, findings, evidence sufficiency, and readiness judgment. | Passing checks are supporting evidence. The QA label does not grant merge/release or make a producer independent. |
| Delivery operations | CI/delivery configuration, operational readiness, integration/publication actions when assigned. | Operation execution and product/security/standards approval remain distinct. |

Combine roles when practical. Split them for durable responsibility or independence reasons rather than every language, framework, or mode. Record an actual actor and assignment when work begins; a table alone appoints nobody.

### Bounded specialist patterns

| Pattern | Useful capabilities and expected return | Keep with broader owner |
| --- | --- | --- |
| Planning/change analysis | Decomposition, composition/integration analysis, change framing; return bounded options, dependencies, and evidence. | Final scope, product direction, and architecture decisions. |
| Backend/language implementation | Authoring, debugging, testing, architecture analysis; return focused change, rationale, and checks. | Cross-system choices and assembled acceptance. |
| Frontend implementation | Typed UI, components, styling, tooling, optional desktop bridge; return bounded behavior and rendered evidence where relevant. | Product flow/policy and backend contract ownership. |
| Visual/UX review | Render relevant states, inspect hierarchy/readability/viewport/interaction, and return reproducible findings with evidence. | Brand/product policy, specialist accessibility audits, and final QA decision. |
| Review/readiness analysis | Analyze changes, findings, tests, and architecture fit; return specific risks, coverage, and proceed/hold recommendation. | Acceptance or publication unless separately assigned. |
| Delivery/recovery support | History, provider surfaces, pipelines, readiness, recovery triage; return bounded operational diagnosis and next action. | Repository privilege and release authority. |

A visual specialist needs actual rendering/inspection capability; a label cannot establish that evidence was collected. A technology-specific specialist is useful only when that technology is present. Select the needed subset of [capabilities](capability-catalog.md), constraints, return conditions, and applicable [protocols](protocols.md).

The accountable parent assesses specialist outputs and integrates them. A return can be partial, blocked, or disputed. Repeated scope overflow suggests a poor boundary and should prompt recomposition rather than silently enlarging the specialist.

## Constraints

These patterns do not activate project roles, appoint an independent reviewer, or grant a principal an operation. Refine names and responsibilities to the project without weakening applicable core obligations.

## Non-Goals

No required seven-role team, language-based hierarchy, one-role-per-process rule, or uniform inheritance model.

## Related Artifacts

- [Composition](composition-and-capabilities.md)
- [Capabilities](capability-catalog.md)
- [Authority](contributor-authority.md)
- [Boundary transitions](delegation-handoff-and-escalation.md)
