---
id: craig-architecture-docs-authoritative-canon-ci-packets-and-finalization
title: Evidence Packets and Final-Head Observation
summary: Explains machine record choices, self-reference, later deltas and durable
  finalization.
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
- ci
- core-guidance
related:
- ../Verification/evidence-and-freshness.md
- ../../../../examples/verification-packet.md
- ../RepoManagement/audit-and-delivery.md
supersedes: []
---

# Evidence Packets and Final-Head Observation

## Purpose

Explains machine record choices, self-reference, later deltas and durable finalization.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

When a project chooses machine evidence, govern its schema, subject/state, selected profile and input identity, producer, check/review records, artifacts/digests, aggregate result, omissions and authority limits. A human summary can derive from it without inventing additional facts. Execution evidence and independent QA judgment remain distinct concerns even when one packet links both.

A committed file cannot reliably state the hash of its own containing commit: changing the recorded hash changes that commit. Separate the state checked from the evidence-containing state and the later observed review/remote head. A companion finalization may link the evidence ID/path/digest, checked state, actually observed head, observation method/time, changed paths, classifications and refresh decision.

If finalization is also committed, identify the head it actually observed rather than claim its own future containing head. Subsequent deltas still need assessment. Provider comments can point to durable records when that is the selected policy; comments, labels and samples do not replace missing proof.

Classify implementation, test, configuration, contract, documentation and evidence changes against the adopted policy. Documentation is not automatically harmless. A fingerprint validates a link, not the truth of a result. The [example](../../../../examples/verification-packet.md) checks explicit schemas, aggregate consistency, digest binding and rerun requirements; it does not query a provider or prove live execution.

Choose proportionate storage and retention. A simple project can retain a concise checked-state note; automated multi-actor gates may need stable schemas and finalization. No exact source packet format is activated globally here.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Digest/freshness](../Verification/evidence-and-freshness.md)
- [Example schemas](../../../../examples/verification-packet.md)
- [Repository audit](../RepoManagement/audit-and-delivery.md)
