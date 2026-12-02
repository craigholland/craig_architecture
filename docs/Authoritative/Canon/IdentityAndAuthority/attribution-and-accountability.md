---
id: craig-architecture-authority-attribution-and-accountability
title: Attribution, Evidence, and Accountability
summary: Separates stable actors, transient execution, authorization basis, action
  outcomes, and evidence preservation.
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
- identity
- authority
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- ../../../../templates/accountability-evidence.md
- ../Persistence/recovery-and-verification.md
supersedes: []
---

# Attribution, Evidence, and Accountability

## Purpose

Let a reviewer understand who acted, in which context, why the operation was permitted, and what actually happened.

## Scope

Use when consequential decisions or operations need later explanation. The [core](../../Identity/core-profile-obligations.md) owns explicit authority, relevant preservation semantics, and meaningful verification. This guide does not impose one audit schema or universal durable logging guarantee.

## Binding Decisions

### Record the distinctions the claim needs

| Concern | Meaning to preserve where relevant |
| --- | --- |
| Stable actor/principal | Continuing identity recognized by the governing boundary. |
| Execution context | Runtime/session/worker or attempt identity, separate from the continuing actor. |
| Acting-for context | Initiator, delegate, capacity, and beneficiary when distinct. |
| Decision basis | Policy/evidence references or versions, operation, target, time, conditions, and decision outcome. |
| Actual effect | Requested, authorized, attempted, committed, provider-accepted, completed, failed, or unknown at the relevant boundary. |
| Review/approval | Scope, eligible reviewer/decision-maker, assessed revision, conditions, unresolved questions, and actual disposition. |

Choose a compact representation suited to the need. Separate stable names from transient runtime identifiers so repeated executions remain attributable. A public pseudonym can differ from internal accountability identity under a declared visibility policy; protecting public presentation does not remove the need to explain internal authority where promised.

### Distinguish evidence from an assertion of success

A policy evaluation log proves only that the evaluation was recorded under its actual mechanism. It does not by itself prove an action committed, a message arrived, or the event record survived a crash. An approval references a decision and scope; a diagnostic saying completed may describe a handler rather than its business effect.

If audit evidence and an action must commit together, identify and verify that actual boundary. Otherwise state what happens when recording fails or an action outcome is unknown. A project can choose stronger durable/effect-linked evidence for a declared operation class; no log API, in-memory list, hash, or timestamp manufactures that guarantee.

### Preserve enough, with declared access

Keep references/versions needed for the explanation promised by the domain. Creation timestamps alone cannot recreate overwritten evidence. Decide retention, correction, redaction, and access with their responsible owners. Prefer evidence meaning over unbounded raw payload collection; do not turn explanatory records into ordinary containers for credentials or unrelated personal data.

User-facing denial, internal diagnostic detail, and restricted investigation evidence can have different visibility. Explain what is safe to disclose under the chosen policy; an error response should not accidentally reveal another resource's existence or private account details. This guide defines no legal retention period or provider-specific logging format.

## Constraints

Author checks, independent technical/security review, architectural approval, and operation execution are separate evidence. A passing check, active status, or source attribution cannot substitute for a missing decision. Use the [evidence aid](../../../../templates/accountability-evidence.md) proportionately.

## Non-Goals

No universal audit database, append-only framework, tamper-proof claim, public actor naming scheme, or complete decision replay is required.

## Related Artifacts

- [Authority route](README.md)
- [Evidence aid](../../../../templates/accountability-evidence.md)
- [Persistence/recovery evidence](../Persistence/recovery-and-verification.md)
