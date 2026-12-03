---
id: craig-architecture-docs-authoritative-canon-verification-evidence-and-freshness
title: Evidence Identity, Digests and Freshness
summary: Makes evidence reconstructible while keeping hashes and timestamps distinct
  from truth.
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
- ../CI/packets-and-finalization.md
- ../../../../examples/verification-packet.md
- ../Architecture/LocalContracts/verification-and-trust.md
supersedes: []
---

# Evidence Identity, Digests and Freshness

## Purpose

Makes evidence reconstructible while keeping hashes and timestamps distinct from truth.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

Identify scope, source inputs/revision, producer, actual method/command and context, outcomes and omissions. Keep observed execution, inspected reasoning and approved decisions separate. A required skipped or blocked check is an incomplete proof condition unless the actual governing policy supplies an eligible disposition; it is never an executed pass.

When a later state differs, inspect the delta and decide which evidence it can invalidate. Source, tests, configuration, contracts, generated outputs and requirements can affect different claims. Documentation or evidence-only changes need classification too. Record the rationale for retained evidence and the owner of required refresh; dates alone cannot establish freshness.

| Digest basis | Exact meaning in the optional example |
| --- | --- |
| Raw bytes | SHA-256 of exactly stored bytes; suitable for binary or exact captured output. |
| Normalized text | Strict UTF-8 decoding, CRLF and CR converted to LF, then UTF-8 SHA-256; no guessed encodings. |
| Canonical JSON | Strict JSON parsed without duplicate keys/non-finite values; keys sorted, compact separators, UTF-8 and one trailing LF, then SHA-256. This is the example's declared serialization, not a claim to implement every canonical-JSON standard. |

Declare the algorithm/basis when a digest is used for comparison. A hash identifies selected bytes under that rule; it does not prove producer authenticity, independence, approval or semantic correctness. Never normalize binary data as text. Preserve suitable logs/artifacts with their relevant input identity; retain only appropriate data and state omissions or redaction limits.

The [packet example](../../../../examples/verification-packet.md) demonstrates schema and cross-record validation with invented revision identifiers and explicit example markers. Its finalization identifies an observed head and linked evidence digest separately; it does not name its own containing commit. Real projects choose retention, digest and head-observation mechanisms explicitly.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Packet/finalization](../CI/packets-and-finalization.md)
- [Example packet](../../../../examples/verification-packet.md)
- [Local-contract trust](../Architecture/LocalContracts/verification-and-trust.md)
