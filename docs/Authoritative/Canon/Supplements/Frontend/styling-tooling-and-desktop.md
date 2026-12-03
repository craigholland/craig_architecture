---
id: craig-architecture-docs-authoritative-canon-supplements-frontend-styling-tooling-and-desktop
title: CSS, Frontend Tooling and Desktop Boundaries
summary: Preserves responsive styling, Vite, optional Tailwind and Tauri capabilities
  with explicit scope.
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
- README.md
- ../../Verification/visual-product-review.md
- ../../RepoManagement/operation-authority.md
supersedes: []
---

# CSS, Frontend Tooling and Desktop Boundaries

## Purpose

Preserves responsive styling, Vite, optional Tailwind and Tauri capabilities with explicit scope.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

| Selected mechanism | Practical guidance / proof |
| --- | --- |
| CSS/responsive interface | Preserve local tokens/cascade/module conventions. Inspect layout, typography, focus/disabled/error states, overflow/clipping, dense/empty content, supported viewport sizes and reduced motion where relevant. |
| Vite/tooling | Inspect actual configuration, package scripts, module/asset resolution, test/build/preview behavior and environment assumptions. Keep frontend workspace changes bounded and retain lockfile/package-manager conventions. |
| Frontend environment | Distinguish build-time bundled configuration from runtime server secrets. Values exposed into client bundles are readable by clients; a familiar environment filename does not make them confidential. |
| Tailwind when adopted | Use existing tokens/variants and readable class composition; extract a useful component/abstraction when repetition obscures intent. Preserve interaction/responsive states. Adoption/migration of the styling system is its own project decision. |
| Tauri when adopted | Treat native command/IPC inputs and capabilities as a distinct trust boundary. Bind narrow filesystem/network/shell permissions to actual user needs; keep web presentation and native operations separate. |

For desktop work, verify the relevant shell/platform rather than extrapolate from a browser preview. Packaging, signing, updater and installer/release policies need their actual owners and evidence. A Tauri permission name is a mechanism, not product/user authorization. Tooling changes that alter deployment or broader CI scope need corresponding assignment authority.

No stack-specific command is invented here. Locate and run the configured checks in their declared environment, inspect output/rendering, and state platform or tool capability gaps. A conceptual review is not a successful build or accessibility audit.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Frontend scope](README.md)
- [Visual/product review](../../Verification/visual-product-review.md)
- [Operation authority](../../RepoManagement/operation-authority.md)
