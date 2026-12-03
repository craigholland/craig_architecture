---
id: craig-architecture-persistence-state-ownership-and-projections
title: State Ownership and Derived Representations
summary: Distinguishes authoritative facts, durable storage, projections, provenance,
  freshness, and recoverability.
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
- persistence
- state
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- recovery-and-verification.md
- ../../../../examples/state-recovery-and-schema-change.md
supersedes: []
---

# State Ownership and Derived Representations

## Purpose

Keep the source of a domain answer clear as data is stored, copied, summarized, and presented.

## Scope

Use when several representations describe the same concept or a consumer relies on a derived answer. The [core](../../Identity/core-profile-obligations.md) owns state/rule ownership and the conditional expectation to explain authoritative sources and refresh, reconciliation, or recovery.

## Binding Decisions

### Identify authority by meaning

Authoritative state is the state an identified owner treats as the source of truth for a stated fact or operation. A durable database is not authoritative merely because it persists data. A cache, replicated copy, artifact file, or event log can have different responsibilities. Identify authority per fact and scope instead of declaring every field in a technology canonical.

A work owner can own completion while an output owner owns report revisions. A report can be authoritative content while a rendered page and notice body are derived. If a rendered document receives independent edits or an external receipt becomes evidence needed by the domain, identify the new fact and its owner; it may no longer be merely a disposable projection.

Durability, authority, availability, and freshness are separate properties. Multiple physical copies can represent one logical owner; several independent facts can share one database. A backup protects retained state but is not automatically a current read model.

### Explain each relevant projection

A projection is a representation computed from other inputs for a purpose: a search index, schedule view, summary, or transformed document. Describe its authoritative inputs and any additional rule versions, external observations, or captured inputs its answer depends on. A timestamp alone may not identify the source version.

Choose the appropriate maintenance method: synchronous update, on-demand computation, asynchronous processing, periodic refresh, or deliberate reconciliation. Explain what freshness means to the consumer, how failures become visible, and whether stale or unavailable answers are allowed for that operation. A search result that lags can be acceptable for discovery while being unsuitable as the final write guard.

When updates can arrive twice or out of order, choose a rule that matches the representation. Replacing a complete snapshot with a strictly newer version differs from applying ordered deltas. A highest-seen version alone cannot repair missing deltas.

### State recovery limits honestly

When choosing a derived representation, prefer a design that can recreate its intended current output from available authoritative inputs and declared transformations, where practical. Preserve the inputs needed for the recovery promise actually chosen. If external observations, retention costs or lossy transformations prevent recreation, state the limitation and the chosen refresh, reconciliation or recovery approach. This preference does not require retaining every historical input, exact historical reproducibility or a universal full-rebuild guarantee.

Full rebuildability is a guarantee requiring available inputs, applicable transformations, and a bounded target. It does not follow from calling something derived. Some projections are completely reconstructible; others need an external provider, retained snapshots, or unavailable historical versions. A deliberately lossy display can have a refresh expectation without historical reproducibility.

State whether the relevant promise is refresh from current truth, reconciliation of divergence, exact historical reconstruction, or recovery from a retained snapshot plus later changes. Identify what is unavailable or lost. Preserve needed inputs where the chosen promise requires them; do not silently promote a derived copy into authority because recovery is inconvenient.

## Constraints

Projection freshness is not authorization freshness. Cross-owner consistency requires its own contract. Storage and actual recovery checks belong with the implementation making those claims.

## Non-Goals

No universal projection format, event log, retention period, full-rebuild guarantee, or physical single database is required.

## Related Artifacts

- [Persistence route](README.md)
- [Recovery and verification](recovery-and-verification.md)
- [Recovery example](../../../../examples/state-recovery-and-schema-change.md)
