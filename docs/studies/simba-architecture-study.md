---
id: simba-architecture-study
title: "Simba: domain-modeling heritage and relevance to Craig Architecture"
summary: "Assesses Simba modeling patterns and the supplied ChatGPT opinion against the historical source collection."
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [simba, domain-modeling, architecture-review, historical-analysis]
related:
  - "./simba-source-inventory.md"
  - "./simba-source-manifest.json"
  - "./craig-architecture-research-findings.md"
  - "../../README.md"
supersedes: []
---

# Simba: domain-modeling heritage and relevance to Craig Architecture

## Context

Status: research for Craig Holland's review, 2026-12-02. This study evaluates historical source and a supplied ChatGPT discussion draft. It does not adopt that draft, define new canon, or authorize changes to Simba or other projects.

## Content

### Finding

Simba is useful to Craig Architecture because it supplies concrete examples of the distinctions a complex domain needs: enduring identity, capacities in which participants act, relationships that affect authority, effective-dated information, work with a lifecycle, specialized work data, requested operations, and recorded occurrences. These concepts give substance to the question of what the architectural core should mean. Dependency rules alone do not discover them.

The useful inheritance is that modeling experience, assessed separately from its Python/SQLAlchemy implementation. The supplied code also demonstrates the cost of coupling those concepts to ambient persistence, current-user state, registries, transport objects, and messaging infrastructure. It provides both positive examples and reasons for the later architecture's boundary and dependency guidance.

ChatGPT's main distinction—learn from Simba's domain concepts without reproducing its complete framework—is supported. Its additional proposals about DDD adoption, RoleAssignment/Execution Binding, immutable history, aggregate ownership, and reliable publication require separate architectural decisions. Some are compatible extensions; they are not all implemented historical facts.

See the [source inventory](simba-source-inventory.md) for precise paths, source IDs, SHA-256 provenance, coverage, and limitations. The [collection manifest](simba-source-manifest.json) records all 1,128 supplied files without copying their contents. The [earlier findings](craig-architecture-research-findings.md) remain the comparison baseline for the four architectural reference repositories.

### 1. Reading the collection and the opinion in context

The [README, S01][S01] identifies a curated extract of a healthcare/telemedicine application, rather than a complete repository or a buildable deployment. It describes the application-specific models, permissions, services, activities, commands, and events as portions of Simba's primary business microservice. UHG is described as a separately deployed common library consumed by Simba and other applications. The sibling folders in this collection do not establish the original package/deployment topology.

That deployment history is contextual testimony from the README; it was not reconstructed from deployment records. The source visibly uses `www.*` application imports and `uhg.*` common-library imports. Missing configuration, contracts, packaging, and entry-point material prevent a complete runtime reconstruction. No historical release date or original commit SHA is supplied.

The [opinion, S02][S02], is `relation_to_craig_architecture.txt`, headed *Simba: Architectural Heritage, Domain-Driven Design & Modern Application Architecture*. It declares version 0.1 and **Foundational Philosophy — Discussion Draft**. The user identifies it as ChatGPT's opinion. Its strong language about what Craig Architecture “embraces,” “adopts,” or “should” require is therefore evaluated as commentary/proposal, not treated as evidence that Craig approved those requirements.

The draft says Simba predates widespread adoption/publication of Clean Architecture and SOLID (lines 24–28). The extract supplies insufficient chronology to establish that claim. Architectural differences are observable without attributing them to an unverified historical timeline.

#### Assessment of the opinion's principal claims

| Opinion claim or direction | Assessment against the supplied material |
| --- | --- |
| Preserve domain insight rather than copy the architecture wholesale | Supported by concrete patterns and their infrastructure coupling. |
| Party and Role separate identity from capacity | Supported by Party, PartyRole, PersonRole, and OrganizationRole relationships. Role combinations remain subject to domain eligibility rules. |
| Relationships can deserve independent representation | Supported, with qualifications: some associations inherit persistent identity; others use composite keys and have no independent history. |
| Temporal models preserve changing facts | Supported by effective-date fields and name/status replacement behavior. Enforcement of universal immutability or non-overlap is not established. |
| A common History value object can support temporal guidance | Future modeling possibility. The historical History bases are ORM mixins inheriting persistent identity, not demonstrated DDD value objects. |
| Party–Role–Assignment–Execution should guide future modeling | An extrapolation. General RoleAssignment and RuntimeMachineAssociation classes were not found in the indexed source; role occupancy and several specific associations do exist. |
| Simba demonstrates rich domain modeling | Supported as a substantial conceptual model with some behavior and validation. This does not establish persistence-independent aggregates or rich behavior in every model. |
| Address/Money illustrate value objects | Reasonable proposal, not a description of these implementations. The application's Address inherits the persisted ContactMechanism; the scan found no hand-authored top-level Money class. |
| Authorization depends on relationships as well as roles | Supported by healthcare-provider/patient and dependant/guarantor checkers. Uniform fail-closed behavior is not established. |
| Revalidate authority at the consequential boundary | Valuable proposal with a historical final-check mechanism to examine. Full invocation, freshness, and transaction guarantees are not proven by the extract. |
| Activities, Commands, Events, and Messages have distinct meanings | Supported by separate constructs and a traced creation path. They do not imply CQRS, event sourcing, or universal framework requirements. |
| Reliable publication needs an explicit durability relationship | A useful candidate discipline. The inspected delay mechanism is an in-memory buffer, not evidence of a transactional outbox. |
| UHG demonstrates reusable capabilities | Supported by the source boundary and README's deployment account. It does not prove every included component was mature, cohesive, or safely reusable. |
| “DerivedInformation” provides traceable supporting evidence | A general conceptual proposal remains plausible, but that named class and a generic derivation/provenance framework were not found. Concrete views and a persisted search projection are present. |
| DDD is a foundational discipline already adopted by Craig Architecture | Proposed in this discussion draft. The four-repository study established compatible concepts and limited named acknowledgment, not this adoption decision. |

These qualifications strengthen the opinion's useful thesis: preserve business meaning while examining the machinery critically. They prevent a proposed modern interpretation from being mistaken for the implementation it describes.

The draft's three-discipline framing also needs supplementation. It discusses application-owned contracts and adapters but gives Hexagonal Architecture no dedicated treatment. Craig's research brief places consumer-owned ports and their explicit composition at the center of infrastructure independence. That emphasis should remain visible alongside DDD, Clean Architecture, and SOLID, together with the philosophy's evolutionary and human/AI working practices.

### 2. Identity, roles, eligibility, and relationships

[Party, S06][S06], is a persistent participant with Person and Organization specializations. [PartyRole, S07][S07], has its own inherited identity and a `party_id`; PersonRole and OrganizationRole represent different capacities. A Party can have multiple role instances without duplicating the Party itself. The active-role relationship filters terminated roles.

This is more expressive than a single “user type” field. It separates who a participant is from what capacity they occupy, and allows business relationships to refer to that capacity. However, the role class supplies the role kind while the role row represents participation. It is not already a general model separating versioned role definitions, assignments, assignment authorization, execution mechanisms, and runtime identity.

The distinction has practical constraints. [PatientRole, S08][S08], contains eligibility validation that rejects particular provider/admin combinations (lines 1162–1180). A future portable description should preserve the ability to state such domain rules rather than promise that every participant may occupy every combination of roles.

Specific association records clarify the range of modeling choices:

- `OrganizationManagedPersonAssociation` and `OrganizationOwnerAssociation` inherit ServiceObject and explicitly connect organization roles to person roles ([S07][S07], lines 119–186).
- `PatientToHealthcareProviderRelationship` inherits ServiceObject and connects the patient/provider roles ([S08][S08], lines 1192–1221). Its shown fields do not establish effective-dated role assignment.
- `OrganizationStaffAssociation` uses the organization/person-role pair as its composite primary key, without inheriting ServiceObject ([S06][S06], lines 620–651).

**Interpretation for Craig Architecture:** choose identity, relationship identity, and temporal lifecycle according to domain meaning. A relationship that needs provenance, reassignment history, or behavior may merit its own entity. A simple association need not acquire a UUID merely to match a universal base class. Agent/runtime distinctions in the opinion are possible applications of this reasoning, not requirements established by Simba's healthcare source.

### 3. Temporal information: useful semantics, incomplete guarantees

There are multiple related implementations, not one interchangeable foundation:

| Source | What is actually declared |
| --- | --- |
| [UHG ServiceObject, S03][S03] | UUID primary key, database-created/update timestamps, and optional data origin. |
| [Application ServiceObject, S04][S04] | Similar persisted fields plus application metadata and an ORM object-session property. It is not an import alias for UHG's class. |
| [UHG History/DefinitiveHistory, S05][S05] | Effective start/end columns; DefinitiveHistory requires a non-null start. Both inherit ServiceObject. |
| [Application History, S09][S09] | Indexed effective start/end columns plus an event-name field; used by personal historical records. |

The clearest concrete transition is `Person.update_name` ([S06][S06], lines 924–947). It examines current names, leaves an unchanged value alone, closes applicable previous records, and appends a new PersonName with a start time. The participant's identity survives the name change. The code expresses an actual business distinction that a simple overwrite would lose.

Activity status and assignee histories apply related ideas to work. `ActivityData.append_status` requires one active status, checks optional predecessor restrictions, uses the same instant for closure and replacement, and creates a transition event ([S13][S13], lines 55–128). The persistent Activity's assignee setters close open history and append an assignment record ([S12][S12], lines 97–130).

These examples do **not** establish complete immutable or bitemporal persistence. The base classes supply fields, not a universal prohibition on edits, overlapping effective intervals, retrospective corrections, deletion, or concurrent replacement. Creation/update timestamps are not by themselves a complete recorded-time history. Name replacement takes wall-clock time internally; the study does not claim clock injection or deterministic replay.

**Interpretation for Craig Architecture:** temporal meaning deserves explicit treatment when the domain needs it. Future guidance would need to distinguish effective time, recorded knowledge, audit attribution, definition revisions, and event history; specify allowed corrections; and assign enforcement to domain behavior and appropriate persistence constraints. The opinion's atomic immutable-history procedure is a proposal for that guidance, not a guarantee supplied by a `History` name.

### 4. Contextual authorization and its architectural boundary

The source substantiates the opinion's strongest authorization insight: an actor's role alone may be insufficient. [HealthcareProviderPatientChecker, S18][S18], checks provider relationships, including dependant/guarantor paths. [PersonDependantChecker, S19][S19], tests the relevant guarantor relationship. [ServicesModelChecker, S17][S17], resolves different records back to their owning person, organization, or Activity so that policy can reason about the resource's context.

This gives concrete meaning to an authorization input: actor identity, acting role, requested operation, target resource, and applicable relationships. A reusable mechanism and a domain-specific decision are separate responsibilities. The application [ServicesCheckerRegistry, S20][S20], binds policy classes to models/roles while UHG supplies the generic checker mechanism.

The implementation also qualifies the opinion's prescriptions:

- [PermissionController, S15][S15], obtains sessions through a process-global registry keyed by thread identity. It can defer resource checks and return provisional success, then exposes `final_check` to revisit accumulated requests. It also exposes disabling/skipping controls.
- [CurrentUser, S21][S21], reads that ambient session and queries the global database. It is not an explicitly supplied, persistence-independent authenticated-context value.
- [ServicePermissionChecker, S16][S16], caches results, permits the recursive-check path, and has a system-user path. A final-check call alone does not demonstrate fresh authorization after state changes.
- The provider-patient checker returns true for a missing resource on some paths ([S18][S18], lines 83–107). Conversely, [UHG's checker registry, S22][S22], raises when no checker is registered and defaults to a non-granted result when none grants access. Calling the whole design uniformly permissive would be inaccurate.

The [database commit hook, S23][S23], checks specific controller/no-commit flags. It does not itself call `final_check`. Missing application entry-point and hook configuration prevent confirmation that every consequential operation performs a fresh check with the intended transaction lifetime. These are source observations, not a claim about exploitability or the original deployed system's security.

**Interpretation for Craig Architecture:** domain-specific authority rules should be independently understandable and testable; application boundaries should supply the required actor/context, and infrastructure should obtain relationship information through deliberate contracts. Exact fail-closed semantics, cache lifetime, privilege handling, and revalidation points require a scoped security/application policy. Merely calling a role “Owner,” or making a property accessible, does not establish authenticated authority.

### 5. Work identity, specialized data, and two Activity implementations

The collection contains two related but distinct designs:

1. **Simba's persistent workflow model.** [Activity, S12][S12], carries request/assignment information, dates, a specialized ActivityData relationship, and predecessor/successor links. [ActivityData, S13][S13], is polymorphic and owns specialized status behavior. [Consent data, S14][S14], adds consent outcomes and status records. The generic work identity is separated from the information a particular workflow requires.
2. **UHG's generic state-machine Activity.** [Activity, S24][S24], supports state guards, progression, state/assignee history, callbacks, and an ActivityStore interface. [AlchemyStore, S25][S25], maps that object into SQLAlchemy-backed storage. The [package README, S26][S26], illustrates named transition methods. This is a useful persistence seam; the extract does not establish that it is the same implementation as, or universally composed into, Simba's persistent Activity hierarchy.

The UHG ActivityStore is a plain class with `save`/`load` methods, not a Python Protocol. The concrete AlchemyStore depends on it and accepts a session. Storage is selected through class-level `set_store`; the Activity also imports event/command/logging machinery and reads wall-clock time. It demonstrates a move toward replaceable storage, not a fully isolated domain core with explicit per-instance composition.

The factory pattern is concrete too. [ActivityCreator, S10][S10], registers subclasses by activity name, chooses a specialized creator or JSONB fallback, and passes a session. [ConsentActivityCreator, S11][S11], constructs specialized data and queues a document command and status-change event. Its implementation also consumes transport-shaped requests, queries ORM state, obtains time, and has generated placeholder text for a missing request. Construction strategy is a useful concept; those mechanisms are not universal factory requirements.

**Interpretation for Craig Architecture:** work merits its own identity when assignment, accountability, deadlines, state, and specialized information are business concepts. A generic Activity framework is optional. Domain work, an operation request, an occurrence, and its transport envelope should remain distinguishable. Explicit invariants and a valid transition model matter more than the choice of metaclass, naming convention, or base class.

### 6. A traced operation and the limits of message/transaction guarantees

The inspected creation path is concrete, rather than inferred from directory names:

1. `ActivityService.CreateActivity` has an API permission decorator, validates the request, constructs a named Command, and directly invokes CreateActivityCommandHandler ([S27][S27], lines 284–292).
2. `CreateActivityCommandHandler` uses `db.session`, loads the requester role, selects an ActivityCreator, creates the data, and flushes ([S28][S28], lines 597–662).
3. The creator constructs the common Activity and specialized data. Its docstring explicitly leaves commit/rollback responsibility with the caller ([S10][S10], lines 57–61).
4. The handler emits completion information and dispatches the creator's queued messages. Its exception path rolls back and emits an error event. A `flush` in the shown success path is not proof of the enclosing database commit.

This is not the only execution route: UHG also has registered command dispatch with pre/post hooks and delayed-message handling ([S29][S29]). A direct `handle_command` call does not itself traverse that registered execution wrapper. Outer decorators/runners may add behavior, but their complete composition is not supplied. Universal transaction ownership cannot be inferred from this one path.

The source separates command/event frameworks and application-specific handlers. It has named business notifications and integration processing, such as [MedicalHistoryEvent, S34][S34], which imports transformed external information into application models. That handler explicitly commits before emitting completion/import-summary notifications, with a comment explaining that a consumer might otherwise read the records before they are written (lines 117–149). This is evidence of deliberate commit-order reasoning. It does not establish atomic database/message durability, one uniform DDD domain-event taxonomy, or an event-sourced source of truth.

The messaging durability limitation is directly visible:

- [Event logging, S30][S30], and [command dispatch, S31][S31], buffer messages in in-memory lists associated with thread identity when delay mode is enabled.
- [DelayedCommandsAndEvents, S32][S32], flushes those caches on context exit. Its shown exit code does not branch on exception status. Function names containing “on_commit” do not establish a database transaction hook or atomic state/message persistence.
- [KafkaLogger, S33][S33], sends serialized messages to a broker and waits for delivery handling. That transport step does not make the preceding application-memory buffer a transactional outbox.

**Interpretation for Craig Architecture:** when durable publication matters, state commit, outgoing records, retries, duplicate effects, acknowledgement, and recovery need an explicit relationship. An outbox is one candidate implementation, as the opinion proposes; no mandatory outbox, broker, command framework, CQRS, or event sourcing has been adopted here. The actual end-to-end delivery guarantees remain unverified.

### 7. Read representations, shared foundations, and coupling

[History views, S35][S35], construct named SQL views from underlying records. PersonNamesView derives search vectors from active names. PersonSearchProjection is a separately persisted table with a search index; its definition alone does not show its complete rebuild/refresh procedure. [The inbound PersonMapper, S36][S36], demonstrates translation from a service representation, but also directly queries the database while populating application models.

These are useful precedents for representations tailored to consumption. They do not prove a comprehensive projection-recovery policy. Nor should a calculated observation or expert-authored domain conclusion automatically be classified as disposable derived data merely because it depends on other information. The opinion's “derived information” topic needs a sharper distinction between rebuildable technical representations and domain information with its own identity/provenance.

UHG demonstrates reusable mechanisms: persisted foundations, permission checkers, Activity storage, message handling, and transport utilities. Its broad catalog also contains many unrelated facilities. The [experimental warning, S37][S37], explicitly identifies that subtree as unstable and untested. A shared-library label is not evidence that every included component is an approved reusable standard.

The same-named application/UHG ServiceObject and History classes differ. That is direct evidence that similar terminology and copied foundations require content comparison; they are not automatically one controlled, versioned contract. This does not establish that all duplication was accidental or inappropriate.

Actual inward independence is limited in the application model: Party imports database, provider/transport, configuration, and service utilities; [MedicalInformation, S38][S38], imports service encryption/translation helpers; several services and handlers query global persistence directly. ActivityService is 4,589 lines and PartyService 2,784 lines at this snapshot ([S27][S27], [S39][S39]). Those sizes are context for cohesion review, not automatic architectural rejection thresholds.

**Interpretation for Craig Architecture:** preserve conceptual owners and meaningful boundaries while allowing implementation to evolve. A cohesive library should earn independent ownership/versioning through stable semantics and actual reuse. Making every reusable idea inherit a common class or import a universal package would confuse philosophy with distribution machinery.

### 8. Relationship to the broader philosophy

| Craig Architecture concern | What Simba contributes | What still requires deliberate design |
| --- | --- | --- |
| Stable core vocabulary | Identity, capacities, relationships, temporal facts, work, requests, occurrences. | Context-specific definitions; a healthcare taxonomy is not universal canon. |
| Clean Architecture | Concrete examples of reasoning worth preserving through technology changes. | Isolate that reasoning from ORM, transport, ambient context, and bootstrap concerns. |
| Hexagonal Ports and Adapters | ActivityStore/AlchemyStore and [PermissionChecker/GRPCPermissionChecker, S40][S40], illustrate capability/implementation seams. | Consumer ownership, narrow contracts, explicit wiring, failure vocabulary, and actual substitution. |
| Python Protocol guidance | Historical ABC/plain-class approaches provide a comparison point. | Protocol is a language representation, not a new name for every interface or a requirement to copy UHG. |
| DDD | Substantial tactical modeling and identifiable domain behavior. | Explicit context maps, aggregate/consistency boundaries, value semantics, language ownership, and adoption status. |
| Canonical/derived state | Effective records, search views, populated service representations. | Identify authoritative ownership and actual refresh/recovery rules. |
| Determinism | Explicit status transitions and recorded history offer observable behavior. | Supply time/random/external inputs where reproducibility is required; history is not proof of determinism. |
| Explore/Exploit | Domain constraints and reusable mechanisms have been shaped by practical business needs. | Assess each concept's stability; source age or number of subclasses is not a maturity score. |
| AI-assisted collaboration | Concrete examples can explain what a model/contract must mean. | This extract does not establish later `__ai__.md` governance, CI evidence, or current project authority. |

The study therefore adds domain semantics to the earlier historical architecture analysis. Clean/Hexagonal guidance helps protect business meaning; SOLID helps keep its implementations cohesive and substitutable; DDD offers language for investigating models and consistency. Craig Architecture also retains its broader concerns about evolution, canonical state, understandable code, reviewable change, and honest evidence. Neither a three-discipline slogan nor a catalog of Simba base classes should replace that philosophy.

### 9. Discussion inputs, not adopted decisions

1. **DDD status and scope.** Whether to adopt named strategic/tactical DDD guidance, and which parts should be optional or triggered by actual complexity. The opinion is a strong proposal, not approval.
2. **Identity and responsibility.** When Party/Role is useful; when role definition, occupancy, assignment history, and execution binding need separate concepts; which semantics remain project-specific.
3. **Temporal discipline.** Effective/recorded time, interval boundaries, corrections, historical mutability, overlap/concurrency rules, and audit attribution. Should this become its own portable modeling supplement?
4. **Contextual authority.** Ownership of authorization policy, explicit actor inputs, relationship freshness, cache/privilege semantics, and consequential-boundary checks. Which decisions belong in security standards or project bindings?
5. **Work and integration.** When work needs an Activity identity; how state transitions and commands/events relate; what consistency and publication guarantees a task must specify before selecting infrastructure.
6. **Concept reuse versus implementation reuse.** Which examples belong in a language-neutral modeling guide, which need Python/persistence supplements, and which should remain a historical case study. No shared library is implied.

A useful next discussion would select one concrete example—such as a participant changing a role or a work item changing assignee—and identify the invariant, temporal meaning, authority, consistency boundary, and required capabilities. That would make future guidance reviewable without declaring a universal entity framework or starting a retrofit.

### 10. Verification and limits

The README and opinion were read in full. The seven source families were recursively inventoried; 626 Python files outside generated Protocol Buffer modules were statically indexed without importing them, and the focused implementations and supporting READMEs listed in the inventory were examined. Indexing the whole tree is not a claim to have close-read or reviewed every implementation path.

No application, test, database, message receiver, migration, or dependency installer was run. Static parsing establishes inspectability, not test success, clinical correctness, production readiness, or end-to-end security/delivery guarantees. No Simba/UHG source was edited. The source manifest and file/line citations make this bounded study reproducible against the supplied extract.

## Notes Or Findings

The source observations and opinion assessment are review evidence. Proposed modeling guidance remains a discussion input and has not been adopted as canon.

## Related Artifacts

- [simba source inventory](./simba-source-inventory.md)
- [simba source manifest](./simba-source-manifest.json)
- [craig architecture research findings](./craig-architecture-research-findings.md)
- [README](../../README.md)

[S01]: ../../../studies/simba/README.md
[S02]: ../../../studies/simba/relation_to_craig_architecture.txt
[S03]: ../../../studies/simba/uhg/uhg/models/service_object.py
[S04]: ../../../studies/simba/models/models/service_object.py
[S05]: ../../../studies/simba/uhg/uhg/models/history.py
[S06]: ../../../studies/simba/models/models/party.py
[S07]: ../../../studies/simba/models/models/roles.py
[S08]: ../../../studies/simba/models/models/person_roles.py
[S09]: ../../../studies/simba/models/models/history.py
[S10]: ../../../studies/simba/activities/activities/creators/activity_creator.py
[S11]: ../../../studies/simba/activities/activities/creators/consent_creator.py
[S12]: ../../../studies/simba/models/models/activities/activity.py
[S13]: ../../../studies/simba/models/models/activities/activity_data.py
[S14]: ../../../studies/simba/models/models/activities/consent.py
[S15]: ../../../studies/simba/uhg/uhg/permissions/controller.py
[S16]: ../../../studies/simba/permissions/permissions/checker.py
[S17]: ../../../studies/simba/permissions/permissions/models/checker.py
[S18]: ../../../studies/simba/permissions/permissions/models/healthcare_provider.py
[S19]: ../../../studies/simba/permissions/permissions/models/patient.py
[S20]: ../../../studies/simba/permissions/permissions/registry.py
[S21]: ../../../studies/simba/services/services/utils/current_user.py
[S22]: ../../../studies/simba/uhg/uhg/permissions/models.py
[S23]: ../../../studies/simba/models/models/database/__init__.py
[S24]: ../../../studies/simba/uhg/uhg/activities/activity.py
[S25]: ../../../studies/simba/uhg/uhg/activities/activity_store_sqla.py
[S26]: ../../../studies/simba/uhg/uhg/activities/README.md
[S27]: ../../../studies/simba/services/services/impl/activity_service.py
[S28]: ../../../studies/simba/commands/commands/activity.py
[S29]: ../../../studies/simba/uhg/uhg/commands/handler.py
[S30]: ../../../studies/simba/uhg/uhg/events/uhg_event_logger.py
[S31]: ../../../studies/simba/uhg/uhg/commands/uhg_command_dispatcher.py
[S32]: ../../../studies/simba/uhg/uhg/message/delayed_commands_and_events.py
[S33]: ../../../studies/simba/uhg/uhg/message/kafka.py
[S34]: ../../../studies/simba/events/events/medical_history.py
[S35]: ../../../studies/simba/models/models/history_views.py
[S36]: ../../../studies/simba/services/services/protobuf_mappers/to_models/party/person.py
[S37]: ../../../studies/simba/uhg/uhg/experimental/WARNING_README.md
[S38]: ../../../studies/simba/models/models/medical_information.py
[S39]: ../../../studies/simba/services/services/impl/party_service.py
[S40]: ../../../studies/simba/uhg/uhg/permissions/permissions_checker.py
