---
id: craig-architecture-persistence-source-reconciliation
title: State and Persistence Source Reconciliation
summary: Records scoped persistence coverage, qualified guarantees, pending decisions,
  source identity, and author verification.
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
- persistence
- source-reconciliation
- author-verification
related:
- ../Authoritative/Canon/Persistence/README.md
- ../Planning/state-guarantee-candidates.md
- ../Planning/initial-release-source-disposition.json
- persistence-source-inputs.json
- persistence-check-inputs.json
- ../Planning/buildout-status.md
supersedes: []
---

# State and Persistence Source Reconciliation

## Context

Author assessment of the state/persistence/consistency increment based on revision `4d1a84a66c5036e8c8114ea5b647717629194472`. That domain-modeling commit was pushed to `origin/main` under Craig's explicit authorization and its remote identity verified. This review concerns the following local increment. Codex authored and assessed it; no independent reviewer, runtime adapter proof, or agent adherence trial is claimed.

Research provenance and project names belong to this maintainer record. Sources supply evidence and questions rather than inherited authority. The guide defines its own terms, examples, and reasoning locally.

## Content

### Delivered scope and authority

Eight guides cover navigation, authoritative/derived state, storage contracts, transactions/concurrency, temporal storage/correction, publication/retries, schema evolution, and recovery evidence. Two content aids and two reasoned examples support state decisions, schema planning, recoverable publication, projection refresh, and compatible stored-unit changes. Navigation, catalog, contracts, and current work status describe the actual outputs.

The Identity core decision continues to own minimum obligations. Explanations and optional patterns add no universal database, ORM base, registry, history hierarchy, generator, outbox, full reconstruction, or authority-revalidation requirement. Example policies bind only their examples. Four [candidate decisions](../Planning/state-guarantee-candidates.md) now supply precise proposed wording, applicability, alternatives, compatibility impact, and evidence for G1 recovery, G2 publication, G3 preserved decision evidence, and G4 schema evolution. All remain draft and unadopted. The remaining P3 authority policy belongs to WP05.

### Reading and source scope

Assessed 30 routed source records: nine Git-pinned references (eight distinct blobs) and 21 focal Simba inputs. The persistence/migration reference was read in full this increment. Earlier architecture/domain readings are reused only at newly verified matching pinned bytes, with current state passages examined. Eleven focused Simba sources were read in full again, including History, status/consent, generic activity/store, cache/dispatch, broker wrapper, and views. Other inputs retain the earlier full or selected reading scope explicitly recorded in the [source witness](persistence-source-inputs.json).

Large activity service, assignment handler, import, Party, and medical subtype inputs are not certified line by line. Their relevant inspected portions support the stated portable distinctions; other product workflows/mechanics and prior inspection limits remain open in their discipline records. No original source imports, tests, deployments, database writes, migration generation, or message dispatch were executed.

### Material reconciliations

1. **Canonical and derived meaning:** Old Coots/Context Atlas and MAE state a stronger universal rebuildability preference, with MAE also preferring relational durability. Current explanations distinguish authority, durability, freshness, current refresh, and historical reconstruction. Stronger source portions remain pending P1/G1 rather than being silently adopted or marked complete.
2. **Output and communication ownership:** five Old Coots Identity inputs distinguish canonical artifacts, rendered views, output versions, notification intent, and delivery attempts. Those lessons are represented without making their outbox-oriented product boundary, exact lifecycle, signoff rules, or cross-owner atomicity universal. Authority remains separately pending where present.
3. **Persistence and migration rules:** the full persistence reference combines portable meaning/review lessons with one ORM base, registry/discovery, generated migrations, a manual-revision ban, and concrete tooling. The guide separates portable semantic/compatibility/execution questions from stack choices. Source-wide generator prescriptions remain pending G4 and WP11. Adapters can depend inward for domain mapping; a stack-specific restriction on declaration imports is not generalized into a ban on all adapter/domain dependencies.
4. **History integrity:** date columns, end-is-null selection, current-status prechecks, and same-time replacement do not establish non-overlap, future/as-of handling, recorded-time preservation, or concurrent-write protection. The consent subtype's partial unique open-status index supports one local constraint; nullable owner scope and closed-period overlap need actual semantics. The guide makes these limits explicit without claiming to have run the ORM.
5. **New authority routing:** full History reading includes SecureToken fields; full consent reading includes an outcome-only `is_consent_granted` method. Their expiry, revocation, temporal validity, and usage policies are now explicitly routed pending WP05. These source records remain unassessed as whole files; current field/method inspection does not certify an authorization model.
6. **Transaction meaning:** shared sessions, commit flags, flush, in-memory state history, and one handler invocation do not prove the application transaction boundary. Generic activity logs before assigning in-memory state; store save flushes without committing. Selected create/import paths separate commit and publication, so later failure/rollback handling cannot by itself undo an already committed change.
7. **Publication:** thread-keyed caches remain in memory and send controls are global. Delay-context exit flushes without branching on exception arguments. Provider flush/callback handling is a transport boundary; concrete wrapper defects and all callback behavior are not executed or certified. These observations support explicit crash/unknown/duplicate windows, not a durable or exactly-once claim. Seven narrow sources can close as revised portable treatments without importing their mechanisms.
8. **Opinion and examples:** the ChatGPT opinion is still a discussion draft. Stronger immutable closure, replay, publication, reconstruction, and automatic revalidation ideas are not adopted through attribution. The new reservation example deliberately chooses a capable atomic store plus retained intent and bounded receipt semantics; its consumer processes complete snapshots. The recovery case bounds current refresh; the schema case protects against stale backfills and marks lossless rollback limits. Neither example is runtime proof.

### Per-source treatment

WP04 portions are covered for 25 records and pending for five: the three stronger rebuildability references, the persistence/migration reference, and the opinion draft. Pending records link both explanatory outputs and the concrete candidate decision surface; this does not mark their stronger source prescription resolved.

Seven more whole-source records are revised. Across all 390 ledger entries, totals are now 27 revised, two excluded, and 361 unassessed. Original identities, pins, source-set membership, comparison fields, and prior WP02/WP03 assessments are preserved.

| Source | WP04 treatment | Whole-source disposition | Pending package(s) |
| --- | --- | --- | --- |
| `oldcoots:docs/Authoritative/Canon/Architecture/Craig-Architecture-Persistence-And-Migrations.md` | pending | unassessed | WP04 |
| `oldcoots:docs/Authoritative/Canon/Architecture/Craig-Architecture.md` | pending | unassessed | WP04, WP08 |
| `oldcoots:docs/Authoritative/Identity/Component-Contract-Map.md` | covered | unassessed | WP05 |
| `oldcoots:docs/Authoritative/Identity/Modular-Component-Model.md` | covered | unassessed | WP05 |
| `oldcoots:docs/Authoritative/Identity/Review/Review-Case-Model.md` | covered | unassessed | WP05 |
| `oldcoots:docs/Authoritative/Identity/SkeletonFlows/Case-Review-Flow.md` | covered | unassessed | WP05 |
| `oldcoots:docs/Authoritative/Identity/System-Model.md` | covered | unassessed | WP05 |
| `context-atlas:docs/Authoritative/Canon/Architecture/Craig-Architecture.md` | pending | unassessed | WP04, WP08 |
| `multiagent_environment:docs/Authoritative/Common/Specs/craig_architecture.md` | pending | unassessed | WP04, WP08 |
| `simba:relation_to_craig_architecture.txt` | pending | unassessed | WP04, WP05 |
| `simba:uhg/uhg/models/history.py` | covered | revised | None for this source |
| `simba:models/models/party.py` | covered | unassessed | WP05 |
| `simba:models/models/history.py` | covered | unassessed | WP05 |
| `simba:activities/activities/creators/activity_creator.py` | covered | unassessed | WP05 |
| `simba:models/models/activities/activity.py` | covered | unassessed | WP05 |
| `simba:models/models/activities/activity_data.py` | covered | revised | None for this source |
| `simba:models/models/activities/consent.py` | covered | unassessed | WP05 |
| `simba:models/models/database/__init__.py` | covered | unassessed | WP11 |
| `simba:uhg/uhg/activities/activity.py` | covered | revised | None for this source |
| `simba:uhg/uhg/activities/activity_store_sqla.py` | covered | unassessed | WP11 |
| `simba:services/services/impl/activity_service.py` | covered | unassessed | WP05, WP11 |
| `simba:commands/commands/activity.py` | covered | unassessed | WP05, WP11 |
| `simba:uhg/uhg/commands/handler.py` | covered | unassessed | WP11 |
| `simba:uhg/uhg/events/uhg_event_logger.py` | covered | revised | None for this source |
| `simba:uhg/uhg/commands/uhg_command_dispatcher.py` | covered | revised | None for this source |
| `simba:uhg/uhg/message/delayed_commands_and_events.py` | covered | revised | None for this source |
| `simba:uhg/uhg/message/kafka.py` | covered | unassessed | WP11 |
| `simba:events/events/medical_history.py` | covered | unassessed | WP11 |
| `simba:models/models/history_views.py` | covered | revised | None for this source |
| `simba:models/models/medical_information.py` | covered | unassessed | WP11 |

The [ledger](../Planning/initial-release-source-disposition.json) records actual destinations and bounded assessment notes. `covered` means the stated portable package portion is represented, not that every source path or guarantee is certified. `pending` blocks completed whole-source disposition. Full source reconciliation and a comprehensive release remain unfinished.

### Provenance and author checks

The source witness records exact commits/tree blobs or collection/file SHA-256, byte counts, inspection/reuse scope, and prior witness references. All nine Git pins/raw blobs matched; all 1,128 original collection file hashes/membership matched its manifest and collection digest. No source ref was fetched or modified.

Environment: Python `3.14.2`, isolated environment, PyYAML `6.0.4`. Repository commands ran with `.venv/Scripts/python.exe`.

| Executed author check | Result |
| --- | --- |
| `tools/docs.py catalog` | Generated current metadata-derived navigation. |
| `tools/docs.py check` | PASS; 66 Markdown artifacts, including four native ontology templates. |
| `tools/docs.py sources` | PASS; 27 revised, two excluded, 361 unassessed; five WP04 portions remain pending. |
| `-m unittest discover -s tools -p "test_*.py"` | PASS; all 39 checker regressions. No checker implementation changed. |
| Original source identity preservation | PASS; all 390 original source identities, immutable pins, membership, comparison fields, and earlier WP02/WP03 assessments retained. Only 30 routed rows changed. |
| Source integrity | PASS; nine Git tree/blob references (eight distinct blobs), matching read-cache text, and all 1,128 collection hashes/membership. |
| Reader independence scan | PASS; all 12 new reader guides/aids/examples contain no source-project names, study dependencies, external links, or absolute paths. |
| Separate-copy validation | PASS; document, source-ledger, and catalog-freshness checks against a copied repository with no adjacent original checkouts. |
| Primary inputs | PASS; 81 primary files fingerprinted; current and copied bytes matched after validation. |
| Git whitespace | PASS for the staged assembled change, including new files. |

The two new examples were reasoned through for commit/dispatch crash windows, operation-key reuse, snapshot reordering, reconstruction scope, stale backfills, unknown values, active-version compatibility, and lossless rollback limits. Their expected outcomes remain unexecuted acceptance cases. No runtime database, migration, provider, concurrency, crash, recovery, or agent-adherence tests were executed. These documentation checks do not prove isolation, durability, actual reconstruction, delivery, or an implementation's conformance to a proposed guarantee.

The [checked-input manifest](persistence-check-inputs.json) records primary repository paths and raw-byte fingerprints at the base revision. This assessment and that manifest are excluded to avoid self-reference; final structural checks include this assessment and its links. Earlier assessments/manifests retain their original checked state. Line-ending conversion can change byte fingerprints without changing document meaning.

## Notes Or Findings

WP04 explanatory authoring and scoped source treatment are implemented. Candidate decisions, independent/integrated review, remaining authority and supplement semantics, agent trials, and release readiness retain their own gates. Check passes do not activate candidate requirements. Standalone-copy checks establish local reference/check closure, not practical agent adherence or production durability.

## Related Artifacts

- [Persistence routes](../Authoritative/Canon/Persistence/README.md)
- [Candidate decisions](../Planning/state-guarantee-candidates.md)
- [Source ledger](../Planning/initial-release-source-disposition.json)
- [Source witness](persistence-source-inputs.json)
- [Checked inputs](persistence-check-inputs.json)
- [Work status](../Planning/buildout-status.md)
