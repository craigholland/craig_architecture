---
id: craig-architecture-architecture-source-reconciliation
title: Architecture Source Reconciliation
summary: Records source-by-source architecture coverage, scoped deferrals, author verification, and preserved provenance.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- architecture
- source-reconciliation
- author-verification
related:
- ../Authoritative/Canon/Architecture/README.md
- ../Planning/architecture-decision-proposals.md
- ../Planning/initial-release-source-disposition.json
- architecture-source-inputs.json
- architecture-check-inputs.json
- ../Planning/buildout-status.md
supersedes: []
---

# Architecture Source Reconciliation

## Context

Author reconciliation of the architecture increment under the approved buildout, based on local revision `ab7bdea`. Codex authored and assessed this work. No independent review or agent adherence trial is claimed. Source material is maintainer evidence only and supplies no inherited authority over the guide.

## Content

### Scope and result

Inspected 24 source records: the three architecture philosophy/index pairs, eight Old Coots Identity references, and ten MAE Common Specs/artifact inputs. Twenty-three are text references; one is an organizational diagram inspected visually. The Old Coots and Context Atlas philosophy files share the same Git blob, so 24 pinned references represent 23 distinct content blobs.

Architecture portions are covered in 16 records and routed to their proper disciplines in eight. Eight whole-source dispositions are now complete: seven revised inputs and one excluded artifact-directory note. Together with the six earlier ontology dispositions, totals are 13 revised, one excluded, and 376 unassessed. Whole-source `unassessed` means final incorporation remains open, even where this increment has covered its architecture portion.

### Reader-facing outputs

- Focused architecture index and practical design vocabulary, including locally defined SOLID/Clean/Hexagonal concepts.
- Component ownership, public contracts, shared mechanisms, and logical/deployment distinctions.
- Explicit behavior, canonical/derived state, deterministic influences, and effect/failure meaning within the approved core.
- A neutral component-map aid, equipment-booking map, and multi-boundary change walkthrough.
- Current navigation and local contracts, with source lineage confined to authoring records.

The core obligations remain the minimum-requirement owner. Additional guarantees are proposals or project-example choices, not newly activated shared requirements.

### Material reconciliations

1. **Source dependencies:** Old Coots/Context Atlas diagrams can read as ports depending on infrastructure; MAE also permits service construction that conflicts with the approved invariant. Current diagrams consistently show adapters depending on inward contracts and outer composition selecting them. Runtime calls are described separately. This applies an already approved decision, not a new exception.
2. **Maturity:** provisional placement remains distinct from permission to reverse dependencies. Resource maturity is judgment, not a runtime role/mode or formula. Repeated source attribution and origin narratives are excluded from the guide.
3. **Recovery and publication:** universal rebuildability, relational-storage defaults, mandatory outbox-oriented boundaries, and exact delivery guarantees are not inferred from source scope. Relevant portions remain pending for WP04, with options in the decision proposals.
4. **Components:** portable ownership and contract mapping are retained. A modular monolith is not made mandatory. Product names, dot-object conventions, actor progressions, reviewer signoff counts, provider choices, and exact schemas remain qualified material for WP03/WP05 rather than universal models.
5. **Authority:** product roles, contributor roles, advisory product output, and repository approval are distinct. A local contract cannot override inherited rules merely because it is more specific. Agentic runtime constitutions, specialization rules, operation controls, and materialization remain for WP07/WP09/WP10.
6. **Diagram scope:** the organizational image is a runtime/role communication picture, not a source-dependency map. It does not show every role/app mentioned in the companion text. No fixed organization, merge hierarchy, or claim of synchronized runtime maturity is carried into architectural canon. Its final agentic treatment remains pending; the original image is not republished.
7. **Planning:** named work-item hierarchies and numerical size examples remain for WP08. Current bounded-work guidance does not turn them into universal gates.

### Per-source disposition

| Source | WP02 treatment | Whole-source disposition | Remaining package(s) |
| --- | --- | --- | --- |
| `oldcoots:docs/Authoritative/Canon/Architecture/Craig-Architecture.md` | covered | unassessed | WP04, WP08 |
| `oldcoots:docs/Authoritative/Canon/Architecture/README.md` | covered | revised | None for this source |
| `oldcoots:docs/Authoritative/Identity/Component-Contract-Map.md` | covered | unassessed | WP03, WP05, WP04 |
| `oldcoots:docs/Authoritative/Identity/Domain-Taxonomy.md` | covered | unassessed | WP03, WP05 |
| `oldcoots:docs/Authoritative/Identity/Modular-Component-Model.md` | covered | unassessed | WP03, WP05, WP04 |
| `oldcoots:docs/Authoritative/Identity/Review/README.md` | routed | unassessed | WP03, WP05 |
| `oldcoots:docs/Authoritative/Identity/Review/Review-Artifact-Format.md` | routed | unassessed | WP03, WP05 |
| `oldcoots:docs/Authoritative/Identity/Review/Review-Case-Model.md` | covered | unassessed | WP03, WP05, WP04 |
| `oldcoots:docs/Authoritative/Identity/SkeletonFlows/Case-Review-Flow.md` | covered | unassessed | WP03, WP05, WP04 |
| `oldcoots:docs/Authoritative/Identity/System-Model.md` | covered | unassessed | WP03, WP05, WP04 |
| `context-atlas:docs/Authoritative/Canon/Architecture/Craig-Architecture.md` | covered | unassessed | WP04, WP08 |
| `context-atlas:docs/Authoritative/Canon/Architecture/README.md` | covered | revised | None for this source |
| `multiagent_environment:docs/Authoritative/Common/Specs/README.md` | routed | unassessed | WP07 |
| `multiagent_environment:docs/Authoritative/Common/Specs/artifacts/README.md` | routed | excluded | None for this source |
| `multiagent_environment:docs/Authoritative/Common/Specs/artifacts/mae_organizational_diagram.png` | routed | unassessed | WP07, WP10 |
| `multiagent_environment:docs/Authoritative/Common/Specs/codex_empowered_app_architecture.md` | routed | unassessed | WP07, WP10, WP09 |
| `multiagent_environment:docs/Authoritative/Common/Specs/craig_architecture.md` | covered | unassessed | WP04, WP08 |
| `multiagent_environment:docs/Authoritative/Common/Specs/mae_organizational_model.md` | routed | unassessed | WP07, WP10 |
| `multiagent_environment:docs/Authoritative/Common/Specs/project_intent.md` | covered | revised | None for this source |
| `multiagent_environment:docs/Authoritative/Common/Specs/repo_topology.md` | covered | revised | None for this source |
| `multiagent_environment:docs/Authoritative/Common/Specs/shared_layer.md` | covered | revised | None for this source |
| `multiagent_environment:docs/Authoritative/Common/Specs/target_project_engagement_model.md` | routed | unassessed | WP07, WP10 |
| `koios_cold:docs/Authoritative/Canon/Architecture/Craig-Architecture.md` | covered | revised | None for this source |
| `koios_cold:docs/Authoritative/Canon/Architecture/README.md` | covered | revised | None for this source |

Exact destinations, package states, notes, and evidence references are in the source ledger. `covered` records actual package-local incorporation; `routed` records an assessed scope transfer; `pending` preserves unfinished material. A pending package blocks a completed whole-source disposition. This does not declare an entire work package complete merely because one source portion is covered.

### Provenance and verification

The [source input witness](architecture-source-inputs.json) records repository, immutable commit, path, Git blob, byte count, and SHA-256 for each of the 24 references. Pinned tree membership and raw Git blob identity were checked without fetching or modifying source refs. Source identities and collection membership remain unchanged.

Environment: Python `3.14.2`, isolated development environment, PyYAML `6.0.4`. Commands ran from the repository root using `.venv/Scripts/python.exe`.

| Executed check | Result |
| --- | --- |
| `tools/docs.py catalog` | Generated current metadata-derived navigation. |
| `tools/docs.py check` | PASS; 39 Markdown artifacts, including four native ontology templates. |
| `tools/docs.py sources` | PASS; 13 revised, one excluded, 376 unassessed. Package states and pending-completion guards validate. |
| `-m unittest discover -s tools -p "test_*.py"` | PASS; 39 regressions, including eight source-coverage cases. |
| Source identity preservation | PASS; all 390 original source identities, pins, memberships, and provenance fields preserved. |
| Selected pinned source objects | PASS; 24 tree references and raw Git blobs verified, representing 23 distinct blobs. |
| Separate snapshot | Document, source-ledger, and catalog-freshness checks all PASS against a copied repository with no adjacent original source checkouts. |
| Git whitespace | PASS. |

The [checked input manifest](architecture-check-inputs.json) records the primary input bytes with repository-relative paths, SHA-256, base revision, and explicit exclusions. This assessment and that manifest are excluded to avoid self-reference; the final structural recheck includes the assessment's links. Raw-byte fingerprints can differ after line-ending conversion without changing document meaning. Earlier assessments retain their own historical input scope.

These are author checks. The source witness proves input identity, not semantic correctness by itself. The examples are explanatory walkthroughs, not an executed booking application or a real adapter's isolation/delivery proof. Separate-copy validation is not an independent review or an agent adherence trial.

## Notes Or Findings

The architecture guidance now has its planned focused explanations and neutral contract-map example at the approved-core scope. Cross-discipline source portions and stronger guarantee decisions remain explicit. This is not a completed comprehensive release, complete source reconciliation, an executed booking application, or an agent trial.

## Related Artifacts

- [Architecture navigation](../Authoritative/Canon/Architecture/README.md)
- [Decision proposals](../Planning/architecture-decision-proposals.md)
- [Source ledger](../Planning/initial-release-source-disposition.json)
- [Source input witness](architecture-source-inputs.json)
- [Checked input manifest](architecture-check-inputs.json)
- [Work status](../Planning/buildout-status.md)
