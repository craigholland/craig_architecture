---
id: simba-source-inventory
title: "Simba source inventory and inspection record"
summary: "Records the Simba source fingerprint, focused source map, inspection method, and verification limits."
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [simba, source-inventory, provenance, evidence]
related:
  - "./simba-architecture-study.md"
  - "./simba-source-manifest.json"
  - "../../README.md"
supersedes: []
---

# Simba source inventory and inspection record

## Context

Status: local-source research provenance, 2026-12-02. This follow-on study was authorized after the original four-repository research. Its [analysis and opinion assessment](simba-architecture-study.md) remains non-binding research for Craig's review.

## Content

### Source identity and authority

- Supplied root: `K:\keven\codex_repo\studies\simba`.
- Context source: `README.md`; ChatGPT opinion: `relation_to_craig_architecture.txt`.
- The README defines a curated, incomplete, read-only historical collection. It describes Simba's business application and the independently reused UHG library; deployment history was not independently reconstructed.
- The opinion declares version 0.1 and `Foundational Philosophy — Discussion Draft`. Its prescriptions have not been promoted to Craig-approved architectural decisions.
- The supplied collection has no original Git repository metadata, branch, or commit SHA. File creation/last-write dates are not used as evidence of original development or adoption dates.
- Original imports use `www.*` and `uhg.*`; the sibling folders are a study arrangement. Packaging, configuration, generated/external contracts, entry points, deployment history, and complete test/runtime dependencies are not reconstructed here.

### Complete collection fingerprint

Every supplied file is listed in [simba-source-manifest.json](simba-source-manifest.json), with its POSIX-style relative path, raw byte length, and raw-byte SHA-256. No source bodies were copied into the research repository.

To compute the collection fingerprint, sort the relative paths using Python's ordinary case-sensitive string ordering. For each path concatenate `path`, one TAB, its lowercase raw-file SHA-256, and one LF. SHA-256 the resulting UTF-8 bytes. The digest includes bytecode, templates, generated modules, and development metadata as supplied; those files are not all architecture evidence.

Collection SHA-256: `97e87f46fb27ef59cbeb3e05b1dff86c6fd8d7bc432041807ba04309fc54856b`.

Total: **1,128 files, 7,057,153 bytes**. At closeout, every path, byte length, raw-file hash, and the collection fingerprint matched the intake snapshot.

### Recursive coverage

| Family | All supplied files | Non-generated Python files statically indexed | Main research concern |
| --- | --- | --- | --- |
| `models/` | 245 | 121 | Identity, capacities, associations, temporal facts, specialized work, views and ORM boundaries. |
| `permissions/` | 60 | 30 | Application-specific relationship/role/resource policy and registry bindings. |
| `services/` | 211 | 120 | Use-case orchestration, transport mapping, ambient actor state, and persistence coupling. |
| `activities/` | 84 | 29 | Common construction and specialized workflow creation. |
| `commands/` | 64 | 33 | Requested operations and concrete business handlers. |
| `events/` | 42 | 20 | Application/integration occurrences and handlers. |
| `uhg/` | 420 | 273 | Shared persistence, permissions, work/state, message and transport mechanisms; experimental status. |
| Root README and opinion | 2 | 0 | Context and discussion-draft interpretation. |

The 716 `.py` files comprise 90 modules identified by `_pb2` naming and 626 other Python files. All 626 were statically indexed for imports, class bases, method names, and source locations; AST parsing succeeded with the available Python interpreter. This is a structural inventory, not a test result or exhaustive code review. The collection also includes 356 `.pyc` files. Generated code, bytecode, rendered assets, localization resources, and IDE metadata were inventoried/fingerprinted rather than treated as independently authored architectural guidance.

### Focused source map

The README and opinion were read in full. Other rows identify focused source examination, which may cover particular classes/methods plus their imports and nearby context rather than every line of a large file. IDs match the study. Links depend on retaining the sibling `studies/simba` collection; they are deliberately outside this independent repository. Line citations in the study refer to this fingerprinted version.

| ID | Exact source path | Lines | Research use | Raw SHA-256 |
| --- | --- | --- | --- | --- |
| S01 | [README.md](../../../studies/simba/README.md) | 709 | Full contextual README: purpose, deployment testimony, seven families, incomplete extract, read-only status. | `1f833f715677f629c87cbaa8e02dd2848d63d0cc2b5a1899a69e8575465782d8` |
| S02 | [relation_to_craig_architecture.txt](../../../studies/simba/relation_to_craig_architecture.txt) | 1157 | Full ChatGPT discussion draft v0.1: claims assessed separately from source and adopted canon. | `de890963cd3322141d6667d9fc262e9964371b6ad4503146747d46283f5be30e` |
| S03 | [uhg/uhg/models/service_object.py](../../../studies/simba/uhg/uhg/models/service_object.py) | 26 | UHG UUID/provenance/timestamp persistence mixin. | `63f0438783461e00a9fb03613890f5f645608b1b4b201f3c27ae4a18eda5ca23` |
| S04 | [models/models/service_object.py](../../../studies/simba/models/models/service_object.py) | 45 | Application persistence mixin and object-session coupling; differs from UHG. | `d8d35c0036b5ec9959ee1d951c617b25bdfbe92657a072227906aa7640c99afa` |
| S05 | [uhg/uhg/models/history.py](../../../studies/simba/uhg/uhg/models/history.py) | 13 | History versus DefinitiveHistory column/nullability semantics. | `2ddb1657645e2fc17fc47e287e367f6c26cad215a87ec9f48b2862f23bc303e7` |
| S06 | [models/models/party.py](../../../studies/simba/models/models/party.py) | 1363 | Party/Person/Organization; association identity; name replacement; framework imports. | `d88ff82babe712d39b24ec7b9a19f62110e43bbd9ce33779b41daa38029a345b` |
| S07 | [models/models/roles.py](../../../studies/simba/models/models/roles.py) | 289 | PartyRole and capacity subtypes; organization association objects. | `997d410f3b22eb4355518f7b4d7a91aef147a5df2a199bfe4b78f8d912a82cce` |
| S08 | [models/models/person_roles.py](../../../studies/simba/models/models/person_roles.py) | 2132 | Patient/provider models, eligibility validation, and relationship fields. | `f28cc9de35186496e28ba92dd801725f3686d064d830f92a7ec938207c538e65` |
| S09 | [models/models/history.py](../../../studies/simba/models/models/history.py) | 825 | Application History and PersonName; differs from UHG History. | `c9500fd928a744b79afa95ecd943b60af8d40b76088e638de45c40092a992a78` |
| S10 | [activities/activities/creators/activity_creator.py](../../../studies/simba/activities/activities/creators/activity_creator.py) | 335 | ActivityCreator registry/fallback, construction, caller-owned commit, dispatch. | `fb0628bc7efd955b16fc44bea0b91b47867e2189855e74932ca5718a9e4b433c` |
| S11 | [activities/activities/creators/consent_creator.py](../../../studies/simba/activities/activities/creators/consent_creator.py) | 79 | Specialized consent construction, queued messages, time and fallback content. | `28791fdb57c508881f26ca8d13d477d401e8c3a17388ba5871ce6739d549cfa3` |
| S12 | [models/models/activities/activity.py](../../../studies/simba/models/models/activities/activity.py) | 258 | Persistent Activity, specialized data link, assignee history, predecessor links. | `1e57938b9fc827e068bd7f9b320ca2dae74381fb6689b399ff8bff26794e7ec4` |
| S13 | [models/models/activities/activity_data.py](../../../studies/simba/models/models/activities/activity_data.py) | 160 | Specialized data base; current status, transition guard/closure, event construction. | `d0f6ffc65fe20e939a07f3eeae75fbbb0659702c513e0c183b6de5b5c10da2b2` |
| S14 | [models/models/activities/consent.py](../../../studies/simba/models/models/activities/consent.py) | 114 | Consent outcomes, specialized data, status records. | `2144bdadaba200a85b5e91d8321271ebf96c74ceb49fb56957c8ffacc3d8494f` |
| S15 | [uhg/uhg/permissions/controller.py](../../../studies/simba/uhg/uhg/permissions/controller.py) | 336 | Thread-keyed controller, deferral/final check, skip/disable mechanisms. | `a16f1dbbe9f68bc0d2510e1e3040a8b2e0ce5aae2bc82c1b8b18e7b42fade408` |
| S16 | [permissions/permissions/checker.py](../../../studies/simba/permissions/permissions/checker.py) | 65 | Application permission dispatch, cached results, recursion/system paths. | `1163ecba8a5dc47e1064cbfc13d507d8c846024c5e3fff970338dfb217573d7c` |
| S17 | [permissions/permissions/models/checker.py](../../../studies/simba/permissions/permissions/models/checker.py) | 160 | Resource-to-owner/context mapping and access-event construction. | `ed030a32758f82de09c227ca5ee2cb3961e40e71d3a497e4ae8b20929d7ca017` |
| S18 | [permissions/permissions/models/healthcare_provider.py](../../../studies/simba/permissions/permissions/models/healthcare_provider.py) | 209 | Concrete provider/patient relationship policy and missing-resource paths. | `839249982a668e3cabe9ea9a7848132f2fbb06781779da29561899f387f5666d` |
| S19 | [permissions/permissions/models/patient.py](../../../studies/simba/permissions/permissions/models/patient.py) | 106 | Dependant/guarantor and patient/provider policy examples. | `a06b209707e3ddf46e9a501546ef31790b7fa141ded1a25a30fa0e5bd230992d` |
| S20 | [permissions/permissions/registry.py](../../../studies/simba/permissions/permissions/registry.py) | 44 | Application bindings of checker registry to roles and database. | `2570c84b45590530bcae2636fd7c07e0658d10fa2f6334d5c17c9dfbc4b8c60b` |
| S21 | [services/services/utils/current_user.py](../../../studies/simba/services/services/utils/current_user.py) | 71 | Ambient current actor/role and global persistence access. | `1d68c4f215ea9f69e745ab2ed7638a81e586a985d314087c8b410db8e620e74e` |
| S22 | [uhg/uhg/permissions/models.py](../../../studies/simba/uhg/uhg/permissions/models.py) | 152 | Generic checker registry, missing-registration error, grant/default handling. | `24f7f90ac10ae65de8bbe179eb7558b9fddf6765e51d1ff973b8fe614fa28c8d` |
| S23 | [models/models/database/__init__.py](../../../studies/simba/models/models/database/__init__.py) | 92 | Database setup/import behavior, scoped session, conditional commit guard. | `3c27540dfda046e904981daa35a11f81d5a953b7cadba924ae0a0412d210edd0` |
| S24 | [uhg/uhg/activities/activity.py](../../../studies/simba/uhg/uhg/activities/activity.py) | 344 | Generic Activity state machine, storage seam, event/time coupling. | `e7c7c297c8d4e04f0b054d13b6e6fccacb83b32d785fcddc35d895bdd2d71571` |
| S25 | [uhg/uhg/activities/activity_store_sqla.py](../../../studies/simba/uhg/uhg/activities/activity_store_sqla.py) | 167 | SQLAlchemy Activity store, mapping, session injection, history serialization. | `1f411b9e8d17688c6de2e7c3b048f31909c40c8561778b861b491e6a88b9d056` |
| S26 | [uhg/uhg/activities/README.md](../../../studies/simba/uhg/uhg/activities/README.md) | 75 | Full Activity README; transition naming conventions. | `eead18d31b9db9f276cf5ec0924cdd3889f875bde609985109ed6edee519519e` |
| S27 | [services/services/impl/activity_service.py](../../../studies/simba/services/services/impl/activity_service.py) | 4589 | Service structure; CreateActivity path, permission decorator, concrete command handler. | `8ef6d463f6d8c46b81a639d037f5c649698163e2bc4974275d2e8c2aea26faf6` |
| S28 | [commands/commands/activity.py](../../../studies/simba/commands/commands/activity.py) | 662 | CreateActivity handler, flush/rollback, creator and message calls. | `5f1aff31079fa2d0919a1eacaa5b8ef3c601a6b55fce7e30d56ed222a07c6747` |
| S29 | [uhg/uhg/commands/handler.py](../../../studies/simba/uhg/uhg/commands/handler.py) | 281 | Registry dispatch, pre/post hooks, delayed execution versus direct handler calls. | `1a054bdb169537dceb91a9602af14f460fa7b9fba31b515edc3d27d9710a1b7f` |
| S30 | [uhg/uhg/events/uhg_event_logger.py](../../../studies/simba/uhg/uhg/events/uhg_event_logger.py) | 82 | Event publishers, in-memory write cache, delay/flush behavior. | `a463f6d6a7fc7afef027c16516c8423e0107b09cab9de92986568abdea4e6fbf` |
| S31 | [uhg/uhg/commands/uhg_command_dispatcher.py](../../../studies/simba/uhg/uhg/commands/uhg_command_dispatcher.py) | 76 | Command publishers, in-memory cache, delay/flush behavior. | `8bcf563d0bbb65835f6737c0ad861dd4cec823b9743b015b67a0abbfc93b4945` |
| S32 | [uhg/uhg/message/delayed_commands_and_events.py](../../../studies/simba/uhg/uhg/message/delayed_commands_and_events.py) | 27 | Delay context manager including exception-insensitive exit implementation. | `16e0ea345145b17bd101508518dcb43cb89949dc7f512676e8c76b64ff94f06f` |
| S33 | [uhg/uhg/message/kafka.py](../../../studies/simba/uhg/uhg/message/kafka.py) | 104 | Kafka transport publication/delivery handling; not database/message atomicity. | `2de433d57141907c4fd020128ae4fe6d0aa2e9b212d849f6b9c4a96c0df551ca` |
| S34 | [events/events/medical_history.py](../../../studies/simba/events/events/medical_history.py) | 624 | External medical-history event import; integration and persistence coupling. | `d8e89ab88cee1ca6c495471249bf18c082d3c0a9792173e731d55882479c24af` |
| S35 | [models/models/history_views.py](../../../studies/simba/models/models/history_views.py) | 239 | SQL-derived name/identification/address views and persisted search projection. | `36a914230e762ee443e280f3ea1bcbc89521318ec14a001699a4a83c62ce849d` |
| S36 | [services/services/protobuf_mappers/to_models/party/person.py](../../../studies/simba/services/services/protobuf_mappers/to_models/party/person.py) | 80 | Incoming Protocol Buffer mapping with additional ORM queries. | `7a7afff1b93f178076a2fff5b75beef2e4d27e158d7264669c2c4f81e8c3d31e` |
| S37 | [uhg/uhg/experimental/WARNING_README.md](../../../studies/simba/uhg/uhg/experimental/WARNING_README.md) | 21 | Full experimental warning: unstable/untested/non-production status. | `f50cbb61d55059b29c5dd870eba44fcd3d4a3baa3ea520c7d767adf672238cef` |
| S38 | [models/models/medical_information.py](../../../studies/simba/models/models/medical_information.py) | 1048 | Domain-shaped medical models, shared fields, service utility imports. | `fe7057cc1e3be108c240f2d11e407864a11f0250837380f75e9efcdbc2098acd` |
| S39 | [services/services/impl/party_service.py](../../../studies/simba/services/services/impl/party_service.py) | 2784 | Service structural breadth and representative orchestration. | `9af8388d99a4ea3fbcec9c63a6ce8ba925db02bfcae8c3038a21baf506a8e7fb` |
| S40 | [uhg/uhg/permissions/permissions_checker.py](../../../studies/simba/uhg/uhg/permissions/permissions_checker.py) | 100 | ABC checker capability and concrete gRPC implementation in one module. | `fe5d46393f3d1feb4de690a7a4995be1a7c04e2394d7e182e1747bb4e4c98718` |

Additional supporting material was inspected for context:

| Source | Use |
| --- | --- |
| [uhg/uhg/commands/README.md](../../../studies/simba/uhg/uhg/commands/README.md) | Full original receiver/handler-registration instructions; not executed. |
| [uhg/uhg/events/README.md](../../../studies/simba/uhg/uhg/events/README.md) | Full original event-receiver/registration instructions; not executed. |
| [uhg/uhg/activities/test_activity.py](../../../studies/simba/uhg/uhg/activities/test_activity.py) | Illustrative state progression and consent guard. The test was read, not run. |
| [services/services/utils/service_decorators.py](../../../studies/simba/services/services/utils/service_decorators.py) | Delivery wrapper structure and coupling; not a complete outer transaction reconstruction. |
| [models/models/relationship.py](../../../studies/simba/models/models/relationship.py) | Legacy generic relationship object carries a removal TODO; not assumed to be the canonical association pattern. |
| [models/models/information.py](../../../studies/simba/models/models/information.py) | Small persisted information example; does not define the opinion's generic DerivedInformation class. |

### Opinion-to-source investigation

The opinion's modeling, authority, temporal, construction, transaction, messaging, projection, reuse, and adoption sections were assessed against the source map. Searches and structural inspection distinguish proposals from named implementations:

- Party/Role, specific association entities, effective-dated records, permission checkers, Activity/ActivityData, construction strategies, message contracts, and read projections are present.
- No top-level class named `RoleAssignment`, `RuntimeMachineAssociation`, `DerivedInformation`, or non-generated `Money` was found in the indexed Python set. This is a bounded naming/structure observation, not proof that no related behavior exists elsewhere or in omitted source.
- Address is a persisted ContactMechanism specialization in this implementation. Its use as a value-object example in future guidance does not describe that historical representation.
- The focused storage/checker contracts use ordinary classes or ABCs. No `typing.Protocol` import was found in the non-generated source index; Protocol Buffer generated message types are a different concept.
- `History`/`ServiceObject` exist in both UHG and the application with different definitions. The study compares them rather than assuming same-name identity.
- No complete production claim follows from importing models, declaring a constraint object, exposing a final-check method, buffering a message, or naming a class as a projection. The full runtime wiring and database migration state remain outside this study's evidence.

### Checks and limits

The source collection is not imported or executed. No dependency installation, database operation, message publication, migration, or original test execution was performed. The static inventory uses only Python's standard library, reads source bytes, and parses syntax without writing `.pyc` files to the collection.

At the Simba-study closeout, before ontology formatting, research integrity checks passed: the saved manifest matched the intake snapshot; all 1,128 source files remained unchanged; all forty focused source hashes and thirteen cited line ranges matched; 107 local links across the six research Markdown files resolved; and reference definitions/code fences were consistent. Staged whitespace validation is completed before the local research commit. No Simba file was edited. These checks support traceability of this bounded study; they do not establish independent architectural acceptance, operational correctness, or adoption of the opinion.

## Notes Or Findings

The manifest supports reproducible source identification. Its fingerprints and inspection checks do not establish production readiness or architectural acceptance.

## Related Artifacts

- [simba architecture study](./simba-architecture-study.md)
- [simba source manifest](./simba-source-manifest.json)
- [README](../../README.md)
