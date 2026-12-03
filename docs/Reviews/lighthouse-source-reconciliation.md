---
id: craig-architecture-docs-reviews-lighthouse-source-reconciliation
title: Lighthouse Architectural Standards Reconciliation
summary: Assess H02 through H08 against five immutable sources, scoped guide requirements and actual fixture evidence.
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
- reconciliation
- source-evidence
- python
related:
- lighthouse-source-inputs.json
- lighthouse-verification.json
- ../Planning/initial-release-source-disposition.json
- ../Authoritative/Canon/DomainModeling/semantic-type-ownership.md
- ../Authoritative/Canon/Supplements/Python/implementation-standard.md
- ../Authoritative/Canon/Persistence/record-identity-standard.md
- ../Authoritative/Canon/Persistence/transactions-and-concurrency.md
- ../../examples/python/README.md
- ../Authoritative/Identity/core-profile-obligations.md
supersedes: []
---

# Lighthouse Architectural Standards Reconciliation

## Context

Pass A addresses H02–H08 under Craig's December 3, 2026 assignment. The freshly fetched target `origin/main` was `4bc1de16f5d80f0f01e30dc63789989bdaf3b8ba`; work uses the separate `reconcile/lighthouse-pass-a` branch. Codex authored and checked this change. This assessment is not independent QA, merge approval, a release or adoption by another project.

All five source documents below were read completely, including constraints, non-goals, approval/status qualifications and implementation limits, from local Git objects at **`e5688cd7941134833ac6102fa8d2d4ab15c07ac4`**. No source code, scripts or workflows were executed, and no source files were changed. The [source witness](lighthouse-source-inputs.json) records exact paths, Git blobs, raw sizes/SHA-256, before/after source state and protected target-file hashes. Historical links are optional maintainer provenance; authoritative explanations require none of them.

## Content

### Exact source locations

Line references in the matrix use these aliases at the single pinned commit:

| Alias | Exact source |
| --- | --- |
| S1 | [docs/architecture/standards/Craig-Architecture.md](https://github.com/craigholland/lighthouse/blob/e5688cd7941134833ac6102fa8d2d4ab15c07ac4/docs/architecture/standards/Craig-Architecture.md) |
| S2 | [docs/architecture/standards/Craig-Architecture-Python.md](https://github.com/craigholland/lighthouse/blob/e5688cd7941134833ac6102fa8d2d4ab15c07ac4/docs/architecture/standards/Craig-Architecture-Python.md) |
| S3 | [docs/architecture/standards/AI_Guidance/Craig-Architecture-AI-Guidance.md](https://github.com/craigholland/lighthouse/blob/e5688cd7941134833ac6102fa8d2d4ab15c07ac4/docs/architecture/standards/AI_Guidance/Craig-Architecture-AI-Guidance.md) |
| S4 | [docs/architecture/standards/README.md](https://github.com/craigholland/lighthouse/blob/e5688cd7941134833ac6102fa8d2d4ab15c07ac4/docs/architecture/standards/README.md) |
| S5 | [docs/architecture/lighthouse-bindings.md](https://github.com/craigholland/lighthouse/blob/e5688cd7941134833ac6102fa8d2d4ab15c07ac4/docs/architecture/lighthouse-bindings.md) |

### Applicability and normative treatment

H02 explains existing semantic ownership and inward dependency rules; it does not create a shared model hierarchy. H03/H04/H06 are preserved in a separately scoped Python implementation standard. H05 retains every technical requirement as a distinct, explicitly selectable Record Identity Standard. H07 adds selectable portable ownership/resource-lifetime rules and a separate SQLAlchemy mapping. The fixture explicitly selects all three standards for its stated scope. Selection records document departures/gaps through the existing adoption mechanism; catalog membership alone activates nothing.

S1:127–128 calls record identity universal and S4:7–11 calls it mandatory in the source context. Craig's assignment explicitly resolves the target applicability: preserve its technical strength under selection while preserving the approved core. This is a deliberate applicability refinement, not an omitted requirement or an unresolved request to change the core. No additional normative decision was needed to implement this scoped result. Craig's review and any downstream project's adoption decision remain separate.

The five protected artifacts—core obligations, initial profile/version policy, approval/deviation policy and both core mappings—retain their exact working bytes and committed contents. The ten universal obligations, seven conditional concerns, ontology and unassigned collection version are unchanged. No new profile schema, obligation ID, fixed language/runtime baseline or release label is introduced.

### Requirement-level reconciliation matrix

Destination aliases are local authoritative owners: [Types](../Authoritative/Canon/DomainModeling/semantic-type-ownership.md), [Python](../Authoritative/Canon/Supplements/Python/implementation-standard.md), [Identity](../Authoritative/Canon/Persistence/record-identity-standard.md), [Transactions](../Authoritative/Canon/Persistence/transactions-and-concurrency.md), [ORM](../Authoritative/Canon/Supplements/Python/orm-and-migrations.md), and [Fixture](../../examples/python/README.md). Each row's proof references the actual fixture tests or inspected guidance; the exact executed commands and outputs are in [verification evidence](lighthouse-verification.json). Common limitation codes are defined immediately after the matrix.

| Finding / original requirement | Exact source location | Authoritative destination | Disposition and applicable scope | Example / verification | Limits |
| --- | --- | --- | --- | --- | --- |
| H02: native entities, values, application dataclasses/enums follow semantic meaning and consumers | S1:40–49; S2:21–27; S3:22,33 | Types: owner table and private-state boundary; Python: semantic ownership | Preserved; portable ownership explanation | Domain Request/RequestNote/RequestStatus; architecture ownership test and actual native transition tests | L1 |
| H02: service input/output validation differs from domain types | S1:46–48; S2:25 | Types: validation-model row and Pydantic explanation; Python | Preserved; application boundary | Inspected explicit distinction; fixture uses native input rather than adding a redundant Pydantic dependency | L1,L2 |
| H02: ORM/provider/SDK shapes translate at boundaries | S1:48; S2:25 | Types; ORM: native return boundary | Preserved; applicable infrastructure boundary | ORM rows map into native values in both repositories; round-trip tests | L1,L3 |
| H02: private execution state allowed; no exploratory/decorator loophole | S1:15,26,49–51; S2:27; S4:48–50 | Types: bounded exception; models-wiring-and-tests | Preserved; private state only | Inspected removal of broad co-location allowance; transaction implementation state remains local, not a competing domain model | L1 |
| H03: all application-defined exceptions centralized domain-owned | S1:53–57; S2:82; S3:23,33 | Python: central domain-owned errors | Preserved; selected Python scope, project-bound path | Six descriptive exceptions in domain/errors; ownership/import and negative-path tests | L1 |
| H03: cohesive organization, documented conditions, framework independence | S1:55; S2:82 | Python; Types language-specific organization | Preserved; selected Python scope | Small cohesive errors module, failure docstrings and outcome flag; domain import checks and content review | L1 |
| H03: native/third-party errors may originate locally; translate when contract requires | S1:57; S2:80–82 | Python: boundary translation | Preserved; selected Python scope | Native ValueError for malformed values; SQLAlchemyError translated to PersistenceFailure in repositories/transaction completion | L3 |
| H03: no unnecessary hierarchy or generic error framework | S1:57; S2:82 | Python | Preserved; selected Python scope | Direct native exception bases; inspected code, no generic framework | L1 |
| H04: all application Protocols consolidated, consuming owner, infrastructure implementation | S1:59–63; S2:33; S3:23,33 | Python: consolidated contracts; packages-and-contracts | Preserved; selected Python scope, no fixed path | contracts/requests and contracts/transactions; application imports only native types/contracts, structural adapters | L1 |
| H04: cohesive responsibility/subject organization; behavior, args/results/failures/guarantees | S2:33–35 | Python | Preserved; selected Python scope | Three narrow Protocols with class/method semantics; AST section checks plus manual content review | L1 |
| H04: narrow Protocols, meaningful ABCs; no speculative interfaces/runtime inspection | S2:31,35; S1:63 | Python; packages-and-contracts | Preserved; selected Python scope | Only capabilities used by actual functions; adapters do not inherit Protocols; no runtime checking | L1 |
| H04: discoverability supports consistent human/AI ownership | S1:150; S3:22–24,33 | Python: consolidation rationale | Preserved; explanatory rationale | Named domain/errors/contracts surfaces and parent contract file index | L1; no agent comprehension trial |
| H05.1: every persistent application record has independent permanent UUID primary `uid` | S1:109–113; S5:16 | Identity: technical requirements | Preserved, explicitly selectable | Both row PKs are UUID `uid`; schema and round-trip tests | L3,L4 |
| H05.2: application creates UUIDv4 | S1:111–113; S2:68–70 | Identity; ORM | Preserved, explicitly selectable | create_request and new-note use case call uuid4; tests check version and distinct identities before storage | L3 |
| H05.3: persistence retains rather than generates/replaces | S1:112–113; S5:34 | Identity; ORM | Preserved, explicitly selectable | No ORM/server defaults; supplied UID round trips; schema checks | L3,L4 |
| H05.4: UUID foreign key named `<entity>_uid` | S1:116; S2:68–69 | Identity; ORM | Preserved, explicitly selectable | RequestNote.request_uid and mapped FK/UUID type; orphan rejection | L3 |
| H05.5: entities, associations and one-to-one records each independently identified | S1:109–111,116–119 | Identity | Preserved, explicitly selectable | Request entity and independent one-to-one note identities | L3; no separate many-to-many fixture |
| H05.6: unique relationship does not remove its own uid | S1:116–119 | Identity | Preserved, explicitly selectable | Unique request_uid and separate note uid; duplicate relationship rejection | L3 |
| H05.7: no composite/auto-increment/natural primary keys | S1:113; S5:34 | Identity | Preserved, explicitly selectable | Both inspected schemas have exactly one UUID PK without generation defaults | L3,L4 |
| H05.8: natural uniqueness is separate | S1:114 | Identity | Preserved, explicitly selectable | reference separately unique; duplicate-reference failure rolls back | L3 |
| H05.9: external identity keeps meaningful name and provider type | S1:121–125; S2:73–75 | Identity: three identities and example | Preserved, explicitly selectable | Self-contained numeric external-job example; no fake provider integration | L2 |
| H05.10: temporary observations/attempts/correlations/credential refs are not automatically records | S1:121–125; S2:74–75 | Identity: classification and scope | Preserved, explicitly selectable | Explicit transient/external classification; bookkeeping boundary from S5:28–30 | L1,L2 |
| H05.11: updates/reconnection/relationship metadata retain UUID | S1:118–119; S2:70–71; S5:47–48 | Identity | Preserved, explicitly selectable | Repeated cancel writes once; note text replacement retains note/parent UID | L3,L4 |
| H05.12: migrations preserve existing UUID values | S2:72–73 | Identity; ORM | Preserved, explicitly selectable | Migration demo inserts request/note then renames business column and back; checks both UID and FK values | L3,L4; only tested naming round trip |
| H05 applicability: preserve strict content without changing shared core | S1:127–128; S4:7–11 versus target assignment §3/H05 | Identity: selection/non-selection; profiles-and-obligations | Refined applicability under explicit user instruction; no new universal obligation | Fixture states selected scope; protected five-file identity audit | L5 |
| H06: absolute production/test imports, existing namespace, no path/packaging workaround | S1:89; S2:15,37,43; S3:35; S5:11 | Python; packages-and-contracts | Preserved; selected Python scope | All active fixture production/tests/script AST checks; unchanged pyproject and guide_fixture namespace | L1; repository tooling not newly migrated |
| H06: module/class/constructor/method/function Google-style meaning | S1:91; S2:84–94,100–102 | Python: element table and examples | Preserved; selected active production | Every explicit production element has docstring; actual dependency/effect/failure content reviewed | L1 |
| H06: properties/private assumptions/fields/Protocols/exceptions | S2:94–99,102; S3:35 | Python: full element table | Preserved; selected active production | active property, _check_scope, Request/Note attributes, error conditions and Protocol methods | L1 |
| H06: proportionate; generated dataclass methods exempt; no boilerplate guarantees | S2:86,102 | Python | Preserved; selected active production | No handwritten generated methods; relevant sections and actual proof limits | L1 |
| H07: service logical boundary; infrastructure resource mechanics | S1:67–70; S2:51–56 | Transactions: ownership standard; ORM | Preserved; selected transaction scope | cancel_and_note consumes TransactionManager; concrete SqliteTransaction handles resource lifecycle | L3 |
| H07: shared repositories do not independently commit; minimal injected consuming capability | S1:72–76; S2:51–56,62; S5:20–22 | Transactions; ORM | Preserved; selected transaction scope | Two injected repositories and shared Session; atomic success/late-failure rollback tests | L3 |
| H07: explicit workflow resource, no hidden global/context-local lookup or generic UoW | S1:72–76; S2:51–56 | Transactions; ORM | Preserved; selected transaction scope | Explicit composition in test setup; Session.info only guards an already injected resource, never locates one | L1,L3 |
| H07: Session worker confinement | S2:54–56; S5:36 | Transactions; ORM | Preserved; mutable ORM resource scope | Cross-worker guard rejects before DB use | L3; no cross-process proof |
| H07: complete reads/release before external waits, fresh mutation/revalidation | S1:78–83; S2:58–64; S5:38–51 | Transactions: phase example; ORM | Preserved; selected transaction scope | No checked-out connection after read; separate Session changes state; fresh transaction rejects stale cancellation | L3; simulated external interval only |
| H07: DB/provider/store not automatically atomic | S1:83–85; S5:65–66 | Transactions; ORM | Preserved; portable boundary explanation | Explicit guide failure examples; no provider-side mutation or inferred atomicity | L2 |
| H07: selected nesting; caught inner failure makes joined outer rollback-only | S2:60–61; S5:22,41–42 | Transactions: failure semantics; ORM | Preserved selected behavior; other nesting choices remain possible | Caught joined failure rolls both changes back; incompatible nested mode poisons outer scope | L3 |
| H07: real read-only enforcement and pooled-state cleanup | S2:61–64; S5:38–42 | Transactions; ORM | Preserved; implementation-specific enforcement | Repository guard plus SQLite query_only rejects UPDATE; next write succeeds; release asserted on test teardown | L3; cooperative, not hostile-code isolation |
| H07: commit/rollback/close, disabled/understood autobegin, fresh state | S2:54–64; S5:36–40 | ORM; Transactions portable responsibilities | Preserved; SQLAlchemy details confined to supplement | autobegin=False; explicit-scope guard, no residual transaction/identity state/connections; import-safe metadata | L3; no injected pool/close-failure proof |
| H07: failed acknowledgement ≠ rollback; distinguish unknown outcome before retry/compensation | S1:81–83; S5:44–48 | Transactions; ORM; Python failure vocabulary | Preserved; portable uncertainty with selected implementation | CommitThenLoseAck actually commits, then raises; failure is outcome_unknown and fresh read finds saved row | L3; no recovery service implemented |
| H08: executable standards alignment without enterprise scaffolding | Target assignment §4; S2:114–116; S5:106–110 | Fixture and linked owners | Preserved; explicitly selected fixture scope | Two native records, three used capabilities, explicit bootstrap/resources, 22 tests and disposable migration | L3,L6 |

Limits: **L1** = bounded AST/content review supports but does not prove arbitrary semantic ownership/docstring quality. **L2** = explanatory coverage, not runtime provider/Pydantic/vault evidence. **L3** = actual Windows single-process temporary SQLite only; no production concurrency, PostgreSQL, other dialect, distributed atomicity or live deployment proof. **L4** = public example operations preserve identity; arbitrary SQL, all migrations and hostile callers are not protected by a database immutability trigger. **L5** = standards review/adoption and formal release remain separate. **L6** = no independent reviewer or fresh-agent comprehension trial appointed for this pass.

### Source dispositions and exclusions

Exactly five Lighthouse records and one pinned source set are appended to the existing ledger. Each has a `split` disposition: H02–H08 reusable content is incorporated/refined into local owners; other topics and project bindings are explicitly excluded from this pass. The original 390 source identities, complete row content, dispositions and package assessments are preserved, as are all earlier review artifacts. The witness audits that preservation rather than rewriting old assessments to describe this new work.

S3's AI execution material is used only to corroborate H02–H06 and current-contract/evidence discipline. It does not activate new enforcement assets, task delivery, roles, workflows or skills. S1's rebuildability material, S2's broader tooling/module heuristics, S4's historical links and S5's deployment/credential/platform mechanisms remain outside this pass. No linked source beyond the five assigned files is imported.

Lighthouse-specific Python 3.15+, `src.backend`, literal errors/contracts paths, PostgreSQL 17/schema/database, SQLAlchemy/Psycopg versions, exact engine implementation, storage error singleton, registration/reconnect/security/PKI behavior and deployment configuration are not universalized. The fixture retains its existing guide_fixture namespace, packaging and pinned optional dependencies; it demonstrates selected semantics using SQLite, not a fallback for Lighthouse.

### Verification and implementation basis

The [native command record](lighthouse-verification.json) contains exact executable/argument vectors, working directory, interpreter/dependency/SQLite environment, exit status and output. It records the initial failing fixture run (a missing `Returns:` section on two staging Protocol methods), the correction, final runs and explicit unexecuted scope. No failed run is relabeled as a pass. All declared documentation, source, example, adoption, tooling-regression and fixture installation/test/migration commands passed: 187 Markdown artifacts, 395 source records, 71 tooling tests and 22 fixture tests. Catalog generation preceded freshness checks; catalog output was normalized to LF without changing meaning.

The implementation uses current official [SQLAlchemy Session basics](https://docs.sqlalchemy.org/en/21/orm/session_basics.html), [Session API](https://docs.sqlalchemy.org/en/21/orm/session_api.html), [transaction management](https://docs.sqlalchemy.org/en/21/orm/session_transaction.html), [UUID type documentation](https://docs.sqlalchemy.org/en/21/core/type_basics.html) and [SQLite PRAGMA query_only](https://sqlite.org/pragma.html#pragma_query_only) as API cross-checks, then tests the installed versions. These are maintainer implementation references, not required adopter reading or architectural authority. Physical SQLite UUID storage is emulated; tested Python values are native UUIDs.

The source witness format `craig-architecture-lighthouse-source-inputs-v1` is governed here: base/source revisions, full-reading scope, per-source raw identity, immutable record counts, before/after source fingerprints, preserved prior row/evidence identities and five protected hashes. The verification format `craig-architecture-lighthouse-verification-v1` is also governed here: environment, initial/final command records, checked implementation file inventory/hashes, exact limitations and review observations. These native evidence records describe author work; they do not create ontology classes, consumer obligations or proof beyond their subjects.

## Notes Or Findings

No unresolved normative conflict remains within H02–H08 after applying the explicit selectable-identity instruction. Craig remains the independent reviewer and decision owner. Downstream selection/deviation decisions remain with the adopting project's authority. H01 and H09–H14 are intentionally untouched; full historical reconciliation is not claimed.

The complete base-to-branch assembled change was inspected for semantic fidelity, local ownership, scope, protected bytes, earlier evidence preservation and honest claims before requesting review. This included the guidance, actual code/tests/migration, navigation/contracts/catalog and the new source/evidence records; it was not a review of only a final evidence commit. The final provenance refinement narrows each new source row to its actual destinations. Git diff cleanliness and successful checks alone do not establish semantic fidelity. Author review observations and evidence inventory accompany the command record.

No merge, tag, release, deployment, collection-version assignment or push to main is authorized or performed by this pass. Delivery is one scoped PR targeting main.

## Related Artifacts

- [Source witness](lighthouse-source-inputs.json)
- [Command evidence](lighthouse-verification.json)
- [Source ledger](../Planning/initial-release-source-disposition.json)
- [Fixture](../../examples/python/README.md)
- [Maintainer entry](../Planning/maintainer-entry.md)
- [Approved core](../Authoritative/Identity/core-profile-obligations.md)
