---
id: craig-architecture-docs-authoritative-canon-supplements-frontend-readme
title: Frontend Implementation and Experience Routes
summary: Maps typed boundaries, UI state, styling, build tooling and desktop capabilities
  to the portable guide.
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
- supplements-frontend
- core-guidance
related:
- typed-ui-and-state.md
- styling-tooling-and-desktop.md
- ../../Verification/visual-product-review.md
supersedes: []
---

# Frontend Implementation and Experience Routes

## Purpose

Maps typed boundaries, UI state, styling, build tooling and desktop capabilities to the portable guide.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

Use [typed UI/state](typed-ui-and-state.md) when TypeScript/React are selected and [styling/tooling/desktop](styling-tooling-and-desktop.md) for CSS, Vite and conditional Tailwind/Tauri work. The project chooses framework versions, package manager, scripts, supported states/platforms and design system.

Frontend implementation owns user-facing composition, state and interaction within its assignment; it does not invent backend domain truth, product policy, privacy/pricing, or release permission. Reuse actual API/permission contracts and translate representations at the client boundary.

Keep technical checks, rendered observations, accessibility scope and product acceptance distinct. Browser build success is not a visual pass; a web preview is not a native-shell security test. [Visual/product verification](../../Verification/visual-product-review.md) defines useful state/viewport/interaction evidence.

This collection preserves established capability breadth rather than claim a complete frontend engineering standard. No current frontend app, package installation, screenshot, Tauri build or browser trial is supplied by these pages. Commands must come from the actual project's bound tooling before being advertised as runnable.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Typed UI](typed-ui-and-state.md)
- [Tooling/desktop](styling-tooling-and-desktop.md)
- [Visual review](../../Verification/visual-product-review.md)
