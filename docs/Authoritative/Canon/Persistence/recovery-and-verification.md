---
id: craig-architecture-persistence-recovery-and-verification
title: Recovery Claims and Verification
summary: Bounds recovery promises and distinguishes reasoned examples, real integration
  checks, and operational evidence.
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
- persistence
- state
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- state-ownership-and-projections.md
- ../../../../examples/state-recovery-and-schema-change.md
supersedes: []
---

# Recovery Claims and Verification

## Purpose

Turn a state guarantee into a specific recovery target and evidence a reader can assess.

## Scope

Use when claiming persistence, reconstruction, recovery, or reliable effects. The [core](../../Identity/core-profile-obligations.md) owns meaningful verification and conditional recovery/publication semantics. This guide does not supply an untested universal guarantee.

## Binding Decisions

### Bound the promise

Name the state or outcome, authoritative inputs, failure scenario, recovery boundary, relevant retained versions, and completion criterion. Decide acceptable data loss or recovery delay where it affects the promise; do not invent quantitative targets for a project. State required external availability, credentials, rule versions, and evidence retention.

| Claim | Useful demonstration | Limit |
| --- | --- | --- |
| Current projection refresh | Recreate the target from a known authoritative snapshot and compare expected facts/version. | Does not reconstruct every historical view. |
| Recovery from backup | Restore a representative backup and validate important application invariants at its recovery point. | Backup existence alone does not prove restoration; later effects may need reconciliation. |
| Snapshot plus changes | Restore the snapshot and apply all required subsequent changes under their ordering/dedup rules. | Missing retained changes invalidate the promised target. |
| Reliable publication | Exercise commit/dispatch/acknowledgement crash windows and show recovery of outstanding intent and duplicate handling. | Does not prove an unrelated recipient outcome. |
| Temporal evidence preservation | Retrieve the versions needed for defined effective/known-as-of answers after correction and restart. | Does not prove every earlier decision can be replayed. |

### Match evidence to the boundary

Pure domain checks establish rule cases. Application checks establish orchestration against declared capabilities. Real adapter/concurrency checks establish the actual storage or provider contract within tested scope. Restart and injected-failure checks examine recovery paths. A production exercise can establish operational facts for its observed environment and revision.

Keep these levels distinct. A fake repository can model conditional saving correctly while the real adapter loses updates. A document checker can validate links while the example describes an impossible guarantee. A generated migration can apply to an empty fixture while failing on supported existing data.

### Verify the assembled recovery

Record the tested revision/input state, actual environment, commands or procedure, expected/observed result, omitted cases, and remaining assumptions. Exercise the smallest meaningful failure scenario for the claim. Compare recovered domain meaning, not just row counts or a successful process exit.

For derived state, verify authority has not been changed by rebuilding. For publication, distinguish outstanding intent, accepted attempts, and recipient effects. For restore, reconcile restored local knowledge with external effects that may already have happened. A restored database can forget a dispatch acknowledgement while the provider retains its effect.

A recovery mechanism needs a declared owner and way to detect unresolved work or divergence if the guarantee depends on them. Repeated attempts without visibility do not establish eventual progress. Claims involving retention, provider limits, or active versions need reassessment when those assumptions change.

## Constraints

Reasoned tables are useful acceptance cases, not executed tests. Author verification is distinct from independent review and approval. Evidence supports only the boundary, input state, and scenarios actually examined.

## Non-Goals

No fixed recovery-time target, universal production exercise, required test framework, or claim that documentation proves runtime behavior is introduced.

## Related Artifacts

- [Persistence route](README.md)
- [State ownership](state-ownership-and-projections.md)
- [Recovery example](../../../../examples/state-recovery-and-schema-change.md)
