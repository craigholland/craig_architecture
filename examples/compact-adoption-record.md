---
id: craig-architecture-examples-compact-adoption-record
title: A Compact Adoption Record
summary: Show how a small project can account for the core without building extra
  governance machinery.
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
- initial-release
- readiness
related:
- ../profiles/core.md
- ../templates/project-binding.md
- ../docs/Authoritative/Canon/Adoption/README.md
- ../docs/Authoritative/Canon/Adoption/consumer-snapshots.md
supersedes: []
---

# A Compact Adoption Record

## Purpose

Provide a short, usable record shape for a simple counting pilot.

## Scope

Illustrative project semantics: a pure total_count function accepts nonnegative integers, rejects booleans/nonintegers/negative values, and returns zero for empty input. The [consumer exporter](../docs/Authoritative/Canon/Adoption/consumer-snapshots.md) supplies the actual immutable source pin and runnable small fixture. This page records no executed check or project acceptance.

## Binding Decisions

### Record once, link the owners

Keep the actual full source commit, active profile lifecycle, unassigned collection version, covered paths, accountable project owner and local-contract path in one binding. Use the supplied snapshot manifest/generated binding for the exact pin; do not copy a branch name or fabricate a release. A short Markdown binding is also permitted. The [ontology](../docs/Authoritative/Canon/Ontology/README.md) supplies its metadata/body shape.

**Additional standards selected: none.** The binding covers the pure `total_count` function in `src/counts.py` and its tests. Python is the implementation language, not a selection of the [Python implementation standard](../docs/Authoritative/Canon/Supplements/Python/implementation-standard.md). There are no persisted records or database operations to bind to the [Record Identity Standard](../docs/Authoritative/Canon/Persistence/record-identity-standard.md) or the [transaction ownership and resource-lifetime standard](../docs/Authoritative/Canon/Persistence/transactions-and-concurrency.md#transaction-ownership-and-resource-lifetime-standard). The core accounting below still applies to this illustrative binding.

The following compact table can live inside that binding. Evidence can point to existing files and one check record; no separate document or validator for each row is needed.

| Concern | Counting-project decision/evidence route |
| --- | --- |
| U01 — traceable adoption | One actual immutable pin, scope and owner; unreleased-version/conformance gap remains explicit. |
| U02 — ontology | Binding and parent contract use the supplied metadata/content templates. |
| U03 — ownership | src/counts.py owns count meaning and its public function. |
| U04 — dependencies | The function imports no outer adapter; inspect its source. |
| U05 — capabilities | Counting needs no external service or port. Reassess when one is added. |
| U06 — behavior | Exact integer/negative/empty rules are explicit and tested. |
| U07 — contracts | One parent __ai__.md covers the coherent source/test area. |
| U08 — authority/work | The actual assignment names owner, implementer, accepted change and handoff; passing tests grant no new authority. |
| U09 — evidence/review | Run the three count tests and applicable document checks; record actual state, outcomes and omitted independent review. |
| U10 — evolution | Keep a simple function; reassess owners/contracts when responsibilities change. |
| C01–C05 and C07 | No enduring participant, capacity, business relationship, consequential history, coordinated persisted update or outgoing publication exists in count quantities. No placeholder model is needed. |
| C06 — derived representations | spec/ is a derived guide copy; its manifest identifies source and hashes. Refresh deliberately and retain the prior pin for comparison. |

### Keep adherence proportionate

The approved core asks for inspectable meaning, ownership, scope and evidence. It does not require a custom JSON adoption schema, bespoke checker, repeated rule prose or one local contract per folder. Reuse actual code/tests, one concise binding, one coherent contract and a check/handoff record. Add machinery when its consumers and risks justify it. If a universal obligation is unmet, record a gap; a short record does not waive it.

## Constraints

This compact example supplements the approved requirement owner; it does not alter statements, claim project conformance, turn grouped conditional reasons into universal inapplicability, or manufacture check results. The actual adopter fills source identity, owner and evidence from real inputs.

## Non-Goals

No new layer, entity framework, role roster, checklist per directory, universal machine format or automatic acceptance.

## Related Artifacts

- [Core profile](../profiles/core.md)
- [Project-binding aid](../templates/project-binding.md)
- [Adoption routes](../docs/Authoritative/Canon/Adoption/README.md)
