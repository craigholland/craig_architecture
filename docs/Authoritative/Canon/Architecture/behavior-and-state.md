---
id: craig-architecture-behavior-and-state
title: Behavior and State
summary: Explains explicit transitions, meaningful failures, reproducible inputs, and canonical versus derived observations.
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
- architecture
- behavior
- state
- determinism
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- principles.md
- boundaries-and-composition.md
- ../../../../examples/component-contract-map.md
supersedes: []
---

# Behavior and State

## Purpose

Make important behavior explainable and verifiable independently of its delivery and storage mechanisms.

## Scope

Explanation of understandable behavior and the conditional state, history, projection, and publication obligations in the approved [core](../../Identity/core-profile-obligations.md). Domain-specific choices remain with the project; stronger universal persistence and delivery guarantees are not added here.

## Binding Decisions

### Describe the transition

Identify the starting state, operation, relevant inputs, preconditions, resulting state, and meaningful rejection. Separate malformed external input from a validly expressed request that the domain rejects. The delivery boundary can validate payload shape while the domain owns the invariant.

For an equipment booking, an interval whose end is not after its start is invalid. An otherwise valid interval may conflict with an existing booking. Those are distinct reasons even if a particular UI displays both as errors.

### Supply the influences

Reproducible reasoning needs the relevant observations and policy inputs. Time, random choices, external observations, units, rounding, and ordering can affect an outcome. Make those influences explicit where they matter. A random seed alone does not make a result reproducible if the algorithm or input order also changes.

An observation can carry its source and relevant time or revision when freshness affects the decision. The project decides whether that evidence is sufficient for the operation. A supplied observation is not automatically current or authoritative merely because it is explicit.

### Distinguish a decision from an effect

```text
decide(current_state, operation, policy_inputs, observations)
    -> accepted(new_state, intended_effects)
    or rejected(reason)
```

This is a possible explanatory shape, not a required event framework. A project can express transitions through functions, methods, records, or other language mechanisms. Application behavior obtains inputs, invokes the rule, and coordinates the chosen persistence and external effects.

Returning an intended notification does not establish that it is committed, queued, sent, or received. A persistence success does not prove an external delivery success. Describe the relationship actually required by the domain and the failures the application can report or reconcile.

### Keep authority and representations clear

Name the authoritative state for the concern. A summary, search result, rendered document, or dashboard can derive from it while preserving a distinct update and recovery policy. If an edit is meaningful input, send it through an owning command rather than treating the projection's storage as a competing rule owner.

A project with consequential history explains continuity, effective periods, replacement, correction, and preservation as applicable. A creation timestamp alone does not explain those semantics. This requirement to explain meaning does not prescribe one temporal model.

### Verify the declared boundary

| Concern | Useful case |
| --- | --- |
| Transition | A valid operation produces the intended state. |
| Invariant | A rejected operation leaves protected state unchanged. |
| External influence | Fixed relevant inputs reproduce the decision. |
| Translation | A provider error becomes the declared application outcome. |
| Concurrency | A stale revision follows the project's conflict policy. |
| Projection | A stale or unavailable view follows the stated freshness/recovery choice. |
| Publication | Failures before and after commit are distinguished under the promised guarantee. |

Choose cases that apply to the changed concern. Unit checks of a pure decision do not establish the real adapter's isolation, recovery, or delivery behavior.

## Constraints

The approved core requires explicit semantics when these concerns exist. It does not select a database, bitemporal model, broker, outbox, or global transaction. The [worked example](../../../../examples/component-contract-map.md) states its own narrower guarantees and omissions.

## Non-Goals

This guide does not claim every real-world observation is deterministic, every projection is fully rebuildable, or every external effect has exactly-once delivery.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Principles](principles.md)
- [Boundaries and composition](boundaries-and-composition.md)
- [Worked example](../../../../examples/component-contract-map.md)
