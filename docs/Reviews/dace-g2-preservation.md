---
id: craig-architecture-dace-g2-preservation
title: DACE G2 Preservation and Traceability Checkpoint
summary: Preserve original source paths, decisions and review subjects while recording the next reconciliation responsibilities additively.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- dace
- preservation
- evidence
related:
- ../Planning/dace-g2-execution.md
- ../Planning/dace-02-path-map.json
- dace-01-baseline.md
- lighthouse-source-reconciliation.md
- post-pass-a-independent-review.md
- dace-assets/dace-g2-preservation.json
- dace-assets/audit_dace_increment.py
supersedes: []
---

# DACE G2 Preservation and Traceability Checkpoint

## Context

DACE-09 is now active continuously under Craig's G2 authorization. Codex is preservation custodian. This new checkpoint assesses the original guide and existing evidence; it does not revise an earlier assessment's subject or approve recovered prescriptions. Main `d3b35c5ae08ba291e064c56b957e67be12c685df` contains merged PR #19. The original consumer/source pin remains `210a98b3eb50a3675b4005881c3825835dcdc905`.

## Content

### Identity and evidence preservation

The [native audit](dace-assets/dace-g2-preservation.json) records each of the original 296 paths as an identity mapping, its original/current working-byte hashes, all review paths present in the pre-increment main with Git blobs and current working hashes, the original draft and the 395-row ledger. It separately records raw working bytes and canonical Git content; line-ending representation is not silently treated as byte identity.

The [existing map](../Planning/dace-02-path-map.json) retains the complete original source blobs, IDs, coordinating content owners and simulated alternatives. No file moved. Future changed destinations or section mappings must be appended in new increment records with source path/ID/subject, exact destination and meaning/applicability disposition. Historical links remain historical; a mapping supplies current destinations without rewriting prior reviews.

### Historical finding continuity

| Finding | Current retained surface / historical disposition | Next accountable treatment; not adoption |
| --- | --- | --- |
| H01 derived-data rebuildability | Persistence/state-ownership-and-projections and core conditional derived-representation concern retain present meaning. The stronger preferred-default proposal was not activated by Pass A. | DACE-04 analyzes exact default wording and exceptions; bring any stronger prescription to G3. |
| H02 native semantic types | DomainModeling/semantic-type-ownership plus Pass A reconciliation. | DACE-04 preserves rule owner and translates only explanation/navigation. |
| H03 domain-owned exceptions | Domain semantics and explicitly selected Python implementation standard. | DACE-04/05 preserve scope; C01 corrects fixture only when released. |
| H04 consuming capability contracts | Architecture boundaries and selected Python Protocol guidance. | DACE-04/05 preserve inward ownership without a universal package hierarchy. |
| H05 record identity | Explicit Record Identity Standard; selection boundary preserved. | DACE-04 preserves selection/UUID guarantees; no core expansion. |
| H06 Python imports/docstrings | Selected Python implementation standard, not language-agnostic obligations. | DACE-05 preserves selected scope; classify nature/relationship/technology independently. |
| H07 transaction lifetime | Explicit selected transaction ownership/session-lifetime standard. | DACE-04 preserves coordinator ownership, wait boundaries and outcome uncertainty. |
| H08 runnable reference | Existing optional Python fixture; R01–R04 still open. | C01 owns bounded correction after baseline and explicit release; no historical test pass is rewritten. |
| H09 optional local-contract enforcement assets | Current LocalContracts verification/trust/automation explanation; old source-ledger dispositions retained. Recovery of every historical asset is not yet demonstrated. | DACE-05 compares actual retained source assets with current explanations; optional mechanisms, no universal enforcement engine. |
| H10 task delivery | Current Planning decomposition/intake/handoff and AgenticDevelopment workflows. | DACE-05 inventories concrete reusable method/aid gaps before choosing additions. |
| H11 skills/protocols/archetypes/workflows | Current portable AgenticDevelopment topic owners and aids. | DACE-05 maps recoverable assets and explicit technology/runtime dependencies; no required roster. |
| H12 CI/QA standards | Current Verification/CI and bounded supplement topics. | DACE-05 evaluates selectable practice coverage and stronger guarantees; reserved meaning choices return to G3. |
| H13 generated migration policy | Persistence/schema-evolution presently allows bound mechanisms; generation alone proves no semantic safety and no generator-only rule is shared. | DACE-04/05 compare a possible selected stack-specific convention. A generator-only prescription requires explicit G3 decision, not source discovery alone. |
| H14 engineering preferences | Current architecture/selected supplement guidance and preserved source ledger. | DACE-04/05 distinguish rationale/default/selected convention from universal obligation; exact additions require source-level evidence and applicable review. |

These entries preserve known subjects and allocate next analysis. They are **not** a claim that H01/H09–H14 have been fully reconciled or that their implementation is complete. Original source IDs, exclusions, revised/split dispositions and prior strengths remain authoritative evidence of their earlier treatments. G2 does not reopen those treatments silently.

### Per-increment review rule

Before accepting each later PR, the integration lead checks original paths/IDs, source rows, requirement-strength/selection boundaries and historical hashes; records every changed current surface under its one content owner; tests affected references/catalog/profile/export behavior; and appends exact old-to-new section/path mappings when useful. Unmapped loss or a changed prescription stops that increment for correction or its actual authority decision. This is a DACE execution check, not a new consumer obligation or ontology system.

## Notes Or Findings

The one-off audit reads source/history and emits only this increment's new evidence. Run `.venv/Scripts/python.exe docs/Reviews/dace-assets/audit_dace_increment.py` from the repository root. It asserts preservation of the original 296 raw working hashes, prior review Git content, original draft, ledger and guarded core/policy/catalog surfaces. The native result supplies exact counts and hashes. Existing R findings are not fixed or invalidated by a structural pass.

This is author/integration evidence. It establishes content preservation at this checkpoint, not independent semantic review, future preservation, complete historical recovery or production conformance. The analysis-only Dot handoff and later material G3 design reviews remain separate.

## Related Artifacts

- [Continuous preservation #6](https://github.com/craigholland/craig_architecture/issues/6)
- [G2 execution record](../Planning/dace-g2-execution.md)
- [Original source ledger](../Planning/initial-release-source-disposition.json)
- [Preserved corrective review](post-pass-a-independent-review.md)
