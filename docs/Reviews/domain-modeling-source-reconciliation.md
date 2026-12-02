---
id: craig-architecture-domain-source-reconciliation
title: Domain Modeling Source Reconciliation
summary: Records scoped domain-modeling coverage, source qualifications, preserved
  provenance, and actual author verification.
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
- domain-modeling
- source-reconciliation
- author-verification
related:
- ../Authoritative/Canon/DomainModeling/README.md
- ../Planning/initial-release-source-disposition.json
- domain-modeling-source-inputs.json
- domain-modeling-check-inputs.json
- ../Planning/architecture-decision-proposals.md
- ../Planning/buildout-status.md
supersedes: []
---

# Domain Modeling Source Reconciliation

## Context

Author assessment of the domain-modeling increment based on revision `991e21c1e168cdaa4f8d2849ead30d339533f7d6`. That architecture commit was pushed to `origin/main` under Craig's explicit authorization and remote identity verified. This assessment concerns the subsequent local domain increment. Codex authored and checked it; no independent review or agent adherence trial is claimed.

Source names, comparisons, and confidence limits remain maintainer evidence. Reader-facing meaning is supplied locally without those sources. Neither this review nor a source opinion grants standards authority.

## Content

### Delivered scope

Eight guides provide task routes and strategic/tactical guidance: language/contexts, identity/values/provenance, participants/relationships, temporal meaning/correction, invariants/aggregates, behavior/construction/storage capabilities, and work/events. A concise model-decision aid and three self-contained examples cover context translation, selective historical correction, and work/output lifecycles. Navigation and local contracts describe the actual surfaces.

These are explanations of approved core obligations and optional patterns. They introduce no universal hierarchy, identifier, aggregate, factory, repository, temporal framework, current-authority guarantee, or publication mechanism. The Identity core decision remains the requirement owner. The plan's review/Owner gate for an expanded normative WP03 bundle remains open; no expanded bundle is silently adopted through active document status.

### Source scope and qualifications

Reconciled domain portions of 48 source records: eight pinned Old Coots Identity inputs and 40 focal Simba inputs. WP03 treatment is `covered` for 47 and `routed` for one experimental warning. This records scoped incorporation or routing, not exhaustive certification of every product workflow or completion of every remaining discipline.

The eight Identity references reuse prior full-text readings at newly verified identical pinned bytes. Their vocabulary/work/intake/output/assignment distinctions are represented in neutral examples; product state labels, dot-object convention, reviewer counts, content labels, and approval/visibility policy are not made universal.

For Simba, all focal files were byte-verified. Python sources were structurally parsed without importing them. Reading scope differs by file: small sources were read in full; large model/service sources received complete class/method inventories plus selected declarations/behavior. The [source witness](domain-modeling-source-inputs.json) records those differences per input. Inventory or hash verification alone is not semantic inspection. Large assignment, account, clinical subtype, and other product-specific paths are not certified by selected readings; mixed sources remain whole-source unassessed.

### Material reconciliations

1. **Identity and values:** the two ServiceObject implementations differ. UUID, timestamps, and data-origin fields support continuity/provenance discussion, not one required base. Persistent identified History classes are not automatically value objects; the separate generic activity histories include frozen records with different roles.
2. **Participation and associations:** Party, capacity-specific roles, eligibility validators, persistent association identities, and composite-key links support meaning-first choices. Some relationships have periods; others do not. The source does not implement one universal versioned role-definition/assignment model. Domain participation, acting context, and permission remain distinct.
3. **History:** name replacement/current-name lookup and view clauses emphasize end-date selection; they do not establish complete future/as-of handling, two-time correction, immutability, or concurrency integrity. One consent subtype has a partial unique open-status index; that does not prove all history constraints. The new two-time example is an explicit illustrative policy, not a claim about source implementation.
4. **Work:** persistent application Activity and the generic library Activity are separate models. Common work identity, subtype data, assignment/status history, output revision, and outcomes are useful distinctions. Factories, registries, inherited callbacks, global stores, and enum names remain optional mechanisms. Specialized creator fallback content and local clock choices are not copied into the guide.
5. **Authority:** controller/checker code contains ambient state, deferred/disabled paths, system or recursive bypasses, caches, and some permissive missing-resource paths. It does not support a blanket claim of fail-closed, current-authority revalidation. WP05 retains qualified policy work; inner reasoning receives declared inputs instead of inheriting ambient ORM/thread context.
6. **State and messages:** creator/handler/import paths mix construction, flush/commit, events, and effects. Deferred commands/events are in-memory caches; delay-context exit flushes without establishing rollback atomicity. Kafka flush/provider reports do not prove database/message atomicity or delivery. Handler execution events can be diagnostics rather than committed business facts. WP04 retains actual guarantee decisions.
7. **Translation and specialization:** external Person mapping, search projections, typed measurement/unit declarations, and specialized result/work models inform explicit translation, unknown values, provenance, and variant choices. Selected clinical calculations and product field taxonomies are not adopted or validated as a shared framework. The opinion draft's generalized DerivedInformation/value-object descriptions are not treated as implementation proof.
8. **Source opinion and independence:** the ChatGPT document is a discussion draft. Broad DDD/Clean/SOLID judgments, chronology, proposed runtime bindings, immutable closure, automatic revalidation, and universal rebuildability are not accepted through attribution. Useful distinctions are explained in the guide; stronger options remain in [decision proposals](../Planning/architecture-decision-proposals.md). Its suggestion to consult the historical collection is not a consumer dependency.

### Per-source disposition

Seven additional whole-source inputs are revised and one warning excluded. Totals across all 390 entries are now 20 revised, two excluded, and 368 unassessed. Mixed records retain pending packages. Earlier WP02 evidence and all source identities, collection membership, comparison fields, hashes, and pins are preserved.

| Source | WP03 treatment | Whole-source disposition | Pending package(s) |
| --- | --- | --- | --- |
| `oldcoots:docs/Authoritative/Identity/Component-Contract-Map.md` | covered | unassessed | WP05, WP04 |
| `oldcoots:docs/Authoritative/Identity/Domain-Taxonomy.md` | covered | unassessed | WP05 |
| `oldcoots:docs/Authoritative/Identity/Modular-Component-Model.md` | covered | unassessed | WP05, WP04 |
| `oldcoots:docs/Authoritative/Identity/Review/README.md` | covered | unassessed | WP05 |
| `oldcoots:docs/Authoritative/Identity/Review/Review-Artifact-Format.md` | covered | unassessed | WP05 |
| `oldcoots:docs/Authoritative/Identity/Review/Review-Case-Model.md` | covered | unassessed | WP05, WP04 |
| `oldcoots:docs/Authoritative/Identity/SkeletonFlows/Case-Review-Flow.md` | covered | unassessed | WP05, WP04 |
| `oldcoots:docs/Authoritative/Identity/System-Model.md` | covered | unassessed | WP05, WP04 |
| `simba:README.md` | covered | revised | None for this source |
| `simba:relation_to_craig_architecture.txt` | covered | unassessed | WP04, WP05 |
| `simba:uhg/uhg/models/service_object.py` | covered | revised | None for this source |
| `simba:models/models/service_object.py` | covered | revised | None for this source |
| `simba:uhg/uhg/models/history.py` | covered | unassessed | WP04 |
| `simba:models/models/party.py` | covered | unassessed | WP04, WP05 |
| `simba:models/models/roles.py` | covered | revised | None for this source |
| `simba:models/models/person_roles.py` | covered | unassessed | WP05 |
| `simba:models/models/history.py` | covered | unassessed | WP04 |
| `simba:activities/activities/creators/activity_creator.py` | covered | unassessed | WP04, WP05 |
| `simba:activities/activities/creators/consent_creator.py` | covered | revised | None for this source |
| `simba:models/models/activities/activity.py` | covered | unassessed | WP04, WP05 |
| `simba:models/models/activities/activity_data.py` | covered | unassessed | WP04 |
| `simba:models/models/activities/consent.py` | covered | unassessed | WP04 |
| `simba:uhg/uhg/permissions/controller.py` | covered | unassessed | WP05 |
| `simba:permissions/permissions/checker.py` | covered | unassessed | WP05 |
| `simba:permissions/permissions/models/checker.py` | covered | unassessed | WP05 |
| `simba:permissions/permissions/models/healthcare_provider.py` | covered | unassessed | WP05 |
| `simba:permissions/permissions/models/patient.py` | covered | unassessed | WP05 |
| `simba:permissions/permissions/registry.py` | covered | unassessed | WP05 |
| `simba:services/services/utils/current_user.py` | covered | unassessed | WP05 |
| `simba:uhg/uhg/permissions/models.py` | covered | unassessed | WP05 |
| `simba:models/models/database/__init__.py` | covered | unassessed | WP04, WP11 |
| `simba:uhg/uhg/activities/activity.py` | covered | unassessed | WP04 |
| `simba:uhg/uhg/activities/activity_store_sqla.py` | covered | unassessed | WP04, WP11 |
| `simba:uhg/uhg/activities/README.md` | covered | revised | None for this source |
| `simba:services/services/impl/activity_service.py` | covered | unassessed | WP04, WP05, WP11 |
| `simba:commands/commands/activity.py` | covered | unassessed | WP04, WP05, WP11 |
| `simba:uhg/uhg/commands/handler.py` | covered | unassessed | WP04, WP11 |
| `simba:uhg/uhg/events/uhg_event_logger.py` | covered | unassessed | WP04 |
| `simba:uhg/uhg/commands/uhg_command_dispatcher.py` | covered | unassessed | WP04 |
| `simba:uhg/uhg/message/delayed_commands_and_events.py` | covered | unassessed | WP04 |
| `simba:uhg/uhg/message/kafka.py` | covered | unassessed | WP04, WP11 |
| `simba:events/events/medical_history.py` | covered | unassessed | WP04, WP11 |
| `simba:models/models/history_views.py` | covered | unassessed | WP04 |
| `simba:services/services/protobuf_mappers/to_models/party/person.py` | covered | revised | None for this source |
| `simba:uhg/uhg/experimental/WARNING_README.md` | routed | excluded | None for this source |
| `simba:models/models/medical_information.py` | covered | unassessed | WP04, WP11 |
| `simba:services/services/impl/party_service.py` | covered | unassessed | WP05, WP11 |
| `simba:uhg/uhg/permissions/permissions_checker.py` | covered | unassessed | WP05, WP11 |

Exact destinations and bounded assessment notes are in the [ledger](../Planning/initial-release-source-disposition.json). `covered` means the stated domain portion has actual destinations; `routed` means assessed scope belongs elsewhere or is excluded with rationale; `pending` blocks whole-source completion. It is not a claim that all source methods or every work-package requirement have received independent review.

### Provenance and author verification

The source witness records immutable commits/Git blobs or collection SHA-256/file hashes, byte counts, and actual inspection scope. All eight pinned Git tree/blob identities matched the earlier witness. Full collection membership and raw-file hashes matched all 1,128 original manifest entries and its collection digest. No source was imported, executed, edited, or fetched.

Environment: Python `3.14.2`, isolated environment, PyYAML `6.0.4`. Commands ran from the repository root with `.venv/Scripts/python.exe`.

| Executed check | Result |
| --- | --- |
| `tools/docs.py catalog` | Generated current metadata-derived navigation. |
| `tools/docs.py check` | PASS; 52 Markdown artifacts, including four native ontology templates. |
| `tools/docs.py sources` | PASS; 20 revised, two excluded, 368 unassessed. |
| `-m unittest discover -s tools -p "test_*.py"` | PASS; all 39 checker regressions. No tool implementation changed. |
| Original source identity preservation | PASS; all 390 identities, pins, source-set membership, comparison fields, and earlier WP02 assessments preserved. |
| Selected source integrity | PASS; eight pinned Git tree/blob identities and all 1,128 collection membership/raw hashes matched. |
| Reader independence scan | PASS; all 12 new guides/aids/examples have no historical source names, study dependencies, external links, or absolute paths. |
| Separate-copy checks | PASS; document, source-ledger, and catalog-freshness checks against a separate copied repository without adjacent original source checkouts. |
| Checked primary inputs | PASS; 65 repository files fingerprinted; bytes still matched after the separate-copy check. |
| Git whitespace | PASS for the assembled change. |

The examples were reviewed for accepted/rejected transitions, history selection, identity continuity, ownership, and stated guarantee limits. Their expected-result tables were reasoned through; no domain runtime or adapter tests were executed. These are author checks, not independent review, agent trials, or a release-readiness result. The source witness proves identity and records scope; it does not prove the truth of every source claim.

The [checked input manifest](domain-modeling-check-inputs.json) records primary input bytes with repository-relative paths, base revision, and SHA-256. This review and its checked-input manifest are excluded to avoid self-reference. The final structural pass includes this review and its links. Older reviews/manifests retain their historical scope and are not refreshed to imply new evidence.

## Notes Or Findings

The domain guidance is authored at approved-core scope. Broader state, authority, supplement, adoption, and release work remains under the approved plan. Independent review, an expanded normative-bundle decision if proposed, and agent adherence trials remain separate gates. Reasoned example tables are not executed domain tests, production adapter proofs, or agent-trial evidence. Local standalone checks do not establish a completed comprehensive release.

## Related Artifacts

- [Domain navigation](../Authoritative/Canon/DomainModeling/README.md)
- [Source ledger](../Planning/initial-release-source-disposition.json)
- [Source witness](domain-modeling-source-inputs.json)
- [Checked input manifest](domain-modeling-check-inputs.json)
- [Guarantee proposals](../Planning/architecture-decision-proposals.md)
- [Current status](../Planning/buildout-status.md)
