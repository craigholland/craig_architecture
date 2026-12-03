---
id: craig-architecture-docs-authoritative-canon-verification-visual-product-review
title: Visual and Product Verification
summary: Defines useful rendered and scenario evidence without equating screenshots
  with acceptance.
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
- ../Supplements/Frontend/README.md
- independent-review-and-findings.md
- ../../Identity/core-profile-obligations.md
supersedes: []
---

# Visual and Product Verification

## Purpose

Defines useful rendered and scenario evidence without equating screenshots with acceptance.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

For user-visible work, identify relevant user outcomes and an inventory of states: initial, populated/dense, empty, loading, error, disabled/focus, and meaningful post-interaction states. Select supported viewports/platforms according to the actual claim. Use the running browser/app when rendering or interaction is the claim; source diffs and passing type checks cannot establish fit, clipping, readable hierarchy or reachable controls.

Exercise normal user controls, not only programmatic state injection. Record the build/state, viewport, scenario, actual interaction, observed result and artifact where retained. Inspect screenshots before using them as evidence. Check keyboard/focus behavior, labels, contrast and motion where relevant, while distinguishing a bounded check from a complete accessibility audit.

Product review reconciles promised behavior, actual flow, setup/onboarding, guidance/copy, error/recovery experience and remaining limitations. At broader integration scopes, inspect relevant cross-feature contracts rather than replay every child check. A visible policy ambiguity returns to its product owner; a visual reviewer does not decide pricing, privacy or entitlement by editing copy.

State unavailable browser/native-shell capability, unsupported platforms and unrendered states explicitly. A screenshot is one observation, not proof of server authority, persistence, all interactions or final product acceptance. [Frontend supplements](../Supplements/Frontend/README.md) give implementation mappings.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Frontend routes](../Supplements/Frontend/README.md)
- [Independent review](independent-review-and-findings.md)
- [Core](../../Identity/core-profile-obligations.md)
