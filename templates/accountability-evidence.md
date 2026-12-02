---
id: craig-architecture-accountability-evidence-aid
title: Accountability Evidence Aid
summary: Offers a proportionate record of actor, authority basis, revision, decision,
  effect, and verification limits.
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
- accountability
- authoring-aid
related:
- ../docs/Authoritative/Canon/IdentityAndAuthority/attribution-and-accountability.md
- authority-decision.md
- ../examples/delegated-revision-approval.md
supersedes: []
---

# Accountability Evidence Aid

## Purpose

Help a reviewer distinguish an attributed action from an assertion that it was authorized or completed.

## Scope

A content aid for [accountability guidance](../docs/Authoritative/Canon/IdentityAndAuthority/attribution-and-accountability.md). Apply the adopting project's ontology, access, retention, and evidence requirements. It adds no audit schema, native template, or universal durable-log requirement.

## Binding Decisions

### Choose evidence for the actual claim

| Item | Meaning where needed |
| --- | --- |
| Actor/execution | Stable principal; initiating actor and acting capacity; separate runtime/attempt id. |
| Scope | Operation, target, tenant/resource, revision/content, and relevant work/delegation reference. |
| Authorization basis | Policy/evidence version or reference, evaluation time, constraints, eligible decision-maker, and actual decision. |
| Effect | Requested/attempted/committed/accepted/completed/unknown, observed boundary, and receipt/outcome reference. |
| Change/failure | Relevant supersession, correction, unavailable evidence, unresolved obligations, and recovery path. |
| Verification | What ran against which input state, expected/observed result, omitted cases, and remaining assumptions. |
| Review/approval | Author versus independent reviewer, decision-maker, approved scope/revision, conditions, and material later changes. |

Use compact references rather than copying credentials or unrelated payloads. State who can inspect the evidence and what remains available after correction/deletion. If atomic action/evidence preservation is promised, identify the real boundary and its check. An unexecuted table or in-memory record does not establish durability.

## Constraints

Preserve the distinction between an intended action, an authorization decision, an attempted effect, and a confirmed outcome. Filling in this aid cannot manufacture approval, independence, or production evidence.

## Non-Goals

No fixed log fields for every request, public naming rule, storage mechanism, retention duration, or automatic decision replay is required.

## Related Artifacts

- [Accountability guidance](../docs/Authoritative/Canon/IdentityAndAuthority/attribution-and-accountability.md)
- [Authority decision aid](authority-decision.md)
- [Delegated revision case](../examples/delegated-revision-approval.md)
