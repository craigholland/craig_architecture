---
id: craig-architecture-examples-verification-packet
title: Illustrative Verification Packet and Finalization
summary: Defines local example schemas and read-only validation with explicit proof
  limits.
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
- worked-example
related:
- ../docs/Authoritative/Canon/Verification/evidence-and-freshness.md
- ../docs/Authoritative/Canon/CI/packets-and-finalization.md
- ../tools/README.md
supersedes: []
---

# Illustrative Verification Packet and Finalization

## Purpose

Demonstrate a concrete inspectable packet without impersonating real check execution or independent QA.

## Scope

The four native files linked below are synthetic examples. Their forty-character revision strings are invented; `is_example` is required to be true and observation is illustrative. They cannot satisfy a real project gate.

## Binding Decisions

### Local example contracts

[Check schema](evidence/checks.schema.json) governs [check packet](evidence/checks.example.json); [finalization schema](evidence/finalization.schema.json) governs [finalization packet](evidence/finalization.example.json). Both use self-contained JSON Schema 2020-12 with no reference resolution. Schema identifiers/versions belong to these example artifacts, not the ontology or an adopted CI/QA profile.

The check packet has a subject, producer, required/optional outcomes and a separately identified unperformed review. The finalization links the checked state and evidence digest to a later illustrative head, explicit changed paths and rerun decision. It avoids naming its own containing commit. Canonical JSON here means sorted keys, compact separators, strict UTF-8 and one trailing LF; raw bytes and normalized text are separately defined by the verification guide.

### Tested repository invocation

From the repository root after installing [tool dependencies](../tools/README.md), use the environment's Python executable:

```text
python tools/check_examples.py
```

The checker validates both schemas and instances, rejects unsupported schema references, checks aggregate versus actual result fields, digest/subject links, contradictory exit codes, relative delta paths and refresh rules. In this example a non-evidence change classified as implementation, or unreviewed documentation, requires rerun. Only the declared evidence subtree can use the evidence classification.

### Confidence and negative cases

The regressions reject a required skip disguised as pass, nonzero pass exit, stale digest/subject, falsely classified evidence, unreviewed documentation, implementation changes without rerun, duplicate/non-finite JSON and missing example markers. They distinguish normalized text from exact bytes and reject invalid UTF-8 for text digests.

The checker does not run packet command strings, fetch schemas, query Git/provider history, prove that path classifications are semantically correct, authenticate a producer, or appoint independent QA. A maliciously false but shape-valid observation can still require substantive review. Real project profiles need their own explicit contract and actual evidence; this simplified example does not claim full compatibility with any other packet format.

## Constraints

All claimed pass outcomes inside the packet are invented fixture values. Actual validation of the fixture is reported separately in the author assessment.

## Non-Goals

No universal evidence schema, hosted CI replacement, remote-head proof or review approval.

## Related Artifacts

- [Evidence/freshness](../docs/Authoritative/Canon/Verification/evidence-and-freshness.md)
- [CI packet guidance](../docs/Authoritative/Canon/CI/packets-and-finalization.md)
- [Tool instructions](../tools/README.md)
