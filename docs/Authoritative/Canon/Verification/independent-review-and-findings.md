---
id: craig-architecture-docs-authoritative-canon-verification-independent-review-and-findings
title: Independent Review and Findings
summary: Separates substantive inspection, tool observations, corrective work and
  acceptance authority.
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
- verification
- core-guidance
related:
- ../AgenticDevelopment/contributor-authority.md
- ../../../../templates/review-record.md
- gate-and-risk-disposition.md
supersedes: []
---

# Independent Review and Findings

## Purpose

Separates substantive inspection, tool observations, corrective work and acceptance authority.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

An author inspecting their work performs useful self-review. Changing the role label or asking the same producing actor to speak as “QA” does not establish independence. Identify the actual reviewer assignment, producer, scope, inspected state and any limitations. A distinct actor also needs sufficient context and a valid assignment; separation alone does not prove review quality.

Inspect the complete requested scope and enough unchanged periphery to understand actual calls, contracts and state. Select relevant lenses: code correctness/negative paths, architecture and concrete composition, security/trust, and product/user outcomes. Record omitted lenses. Automated checks, scans, provider reviews and screenshots are supporting observations; assess their scope and reproduce or qualify their material findings.

| Finding concern | Record |
| --- | --- |
| Observation | Concrete affected surface and inspected evidence/reproduction. |
| Consequence | Behavior, invariant, exposure or user impact; severity/confidence according to the bound policy. |
| Correction | Bounded required change or decision and responsible owner. |
| Disposition | Open, addressed with evidence, unsupported/not reproducible with rationale, or explicitly accepted/deferred by the eligible decision owner. |

A no-finding review names examined scope, method and residual gaps. It does not mean every possible issue is absent. Distinguish a confirmed defect, missing evidence, a threat-model uncertainty and a design suggestion.

Return findings to the corrective owner; inspect changed evidence/state on re-review. A reviewer who also repairs code must describe the changed independence boundary honestly. Passing tests do not silently resolve a finding, and a provider thread marked resolved is not proof of repair. Review acceptance covers the stated review scope; [operation authority](../RepoManagement/operation-authority.md) still governs merge/publication.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Contributor authority](../AgenticDevelopment/contributor-authority.md)
- [Review aid](../../../../templates/review-record.md)
- [Gate boundary](gate-and-risk-disposition.md)
