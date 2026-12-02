---
id: craig-architecture-identity-authority-source-reconciliation
title: Identity and Authority Source Reconciliation
summary: Records scoped identity/authority uptake, implementation confidence limits,
  pending decisions, provenance, and author checks.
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
- identity
- authority
- source-reconciliation
- author-verification
related:
- ../Authoritative/Canon/IdentityAndAuthority/README.md
- ../Authoritative/Canon/AgenticDevelopment/contributor-authority.md
- ../Authoritative/Canon/RepoManagement/operation-authority.md
- ../Planning/authority-guarantee-candidates.md
- ../Planning/initial-release-source-disposition.json
- identity-authority-source-inputs.json
- identity-authority-check-inputs.json
- ../Planning/buildout-status.md
supersedes: []
---

# Identity and Authority Source Reconciliation

## Context

Author assessment of the identity/contextual-authority/accountability increment based on `b858430de6bdede64c166f38809781530110b8fb`. That persistence commit was pushed to `origin/main` under Craig's explicit authorization, and the remote revision matched. This assessment concerns the subsequent local increment. Codex authored and checked it; no independent architectural/security reviewer or runtime security test is claimed.

Source projects, comparisons, and study lineage stay in this maintainer record. The guide supplies its own definitions, examples, and owner routes without reader dependence on historical repositories, provider pages, or this research. Source status and opinion do not grant architectural authority.

## Content

### Delivered scope and requirements boundary

Eight identity/authority guides explain actor/authentication, acting context/policy, resource scope/relationships, freshness/revocation, delegation/privilege, attribution/evidence, authority boundaries, and task routes. Two scoped discipline-owner guides cover contributor authority and repository operation authority without pretending to complete WP07/WP10. Two content aids and three worked cases demonstrate contextual read access, changing authority during queued work, and delegated revision-bound approval.

The approved core and approval policy remain the requirements owners. These explanations adopt no universal account/role hierarchy, controller, provider, freshness threshold, automatic revalidation, bypass, or durable audit framework. Four [authority candidates](../Planning/authority-guarantee-candidates.md) prepare A1 outcomes, A2 freshness/revocation boundaries, A3 delegated/privileged scope, and A4 accountable evidence. All remain draft and unapproved. Earlier state candidates retain their own unadopted scope.

### Reading scope

Reconciled 44 references: the 36 already routed WP05 inputs plus eight canon references for adjacent agent/delegation and repository authorization/audit owners. These comprise 25 Git-pinned references (22 distinct blobs) and 19 focal Simba records.

Nine account-link/auth/source-host texts were read in full, including both provider registration bindings and the full provider-auth failure matrix. Four Old Coots canon texts were read fully, their three identical Context Atlas counterparts share that reading, and both delegation variants were compared. The delegation difference is in link layout, with one raw UTF-8 BOM retained in the source fingerprint. Eight earlier Identity texts reuse prior full-text reading at verified identical bytes.

Nine permission/controller/checker/registry/current-user sources were read in full again. Party management/eligibility and role policy methods received targeted current reading plus prior structural/selected readings. Earlier full History/consent/creator/Activity reading is reused at verified identical bytes. Large service/assignment inputs retain their actual earlier selected-method scope. The [witness](identity-authority-source-inputs.json) records each input's exact identity and reading/reuse limits. Hash verification or an AST inventory alone is not semantic review.

### Material reconciliations

1. **Evidence versus authority:** local account, accepted session, provider subject/link, resource grant, product eligibility, and approval answer different questions. External sign-in is not general identity proofing, competence validation, resource permission, or repository authority. Older professional-validation phrasing is qualified by the explicit narrower provider-sign-in evidence. No required professional/developer provider, owner/admin threshold, product roster, or automatic linking is generalized.
2. **Provider and development limits:** callback failure taxonomy, collisions, stale/revoked evidence, limited diagnostics, and explicit outcomes inform portable meaning. Exact OAuth/OIDC settings, scopes, provider App choices, session/cookie/CSRF mechanics, popup rules, rate limits, bootstrap rows, and hosted-development exceptions stay pending WP10. Their current provider behavior and production security adequacy were not independently verified.
3. **Policy context:** participant versus capacity, actor versus selected role, and target/relationship context remain explicit. Simba actor/role lookups and registry checks can combine multiple role grants; that does not prove a selected role is bound to the actor or supply a universal rule-combination policy. Caller-provided context is not automatically accepted evidence.
4. **Bypass, deferred and failure paths:** controller checks can return True while queued for later checking, skip final checks, or use a disabled checker. Facade and transport code have system/recursive/always-allow paths and caches; `in_check` restoration in the facade lacks a finally boundary. Some resource-missing/provider relationship paths grant. These are qualified observations, not proof of uniform fail-closed, safe exception restoration, current evidence, or a complete permission model. No source code is repaired or imported.
5. **Time and consent:** History contains SecureToken expiry/activity/context fields; consent's helper checks its outcome. Neither proves action-time expiry/revocation enforcement or retrospective decision validity. Freshness, effective/recorded time, cache scope, in-flight work, and actual enforcement boundaries are explained separately. A recheck is not atomic with a later independent provider effect.
6. **Attribution:** controller audit publication is commented out, and CurrentUser access logging can substitute system identity when the actor is missing. Mutable ambient context and event construction are not durable, correct action-time attribution proofs. The new guide distinguishes initiator, principal, executor, evidence basis, attempted effect, and confirmed outcome without adopting a fixed audit schema.
7. **Cross-discipline ownership:** canon agent/delegation sources distinguish accountability from bounded execution, mode, protocol, skill, handoff, and escalation. Repository sources distinguish principal/runtime, operation/target, review, merge, release, workflow mutation, and provider controls. Initial local owner guides explain compatible core boundaries. Complete protocol/runtime hierarchies, mandatory structured handoff shapes, provider enforcement/default credential prescriptions, and full principal/branch catalogs remain with WP07/WP10 and relevant approval gates.
8. **Opinion and normative authority:** the ChatGPT draft's stronger role-binding, current-authority, immutable evidence, and replay ideas remain proposed. A1-A4 now make their applicability and alternatives concrete; active explanatory guidance and example-local policies do not adopt that normative bundle. Security-oriented/architectural review and the eligible decision-maker remain separate from author checks.

### Disposition meaning and limits

WP05 portions are covered for 43 inputs; the opinion draft remains pending its stronger authority decisions. Twenty-two more whole-source records are revised. Across 390 ledger entries, totals are 49 revised, two excluded, and 339 unassessed.

Completed disposition here means portable uptake has been reconciled within stated scope. Exact product schemas, policies, provider thresholds, rosters, and uninspected display/setup helpers are deliberately excluded from shared guidance; this does not certify every method or describe an entire implementation as reviewed. Large mixed service/mechanism files and broader provider/workflow sources remain pending in their owning packages. Revisions preserve all original provenance and prior WP02/WP03/WP04 assessment records.

| Source | WP05 treatment | Whole-source disposition | Pending package(s) |
| --- | --- | --- | --- |
| `oldcoots:docs/Authoritative/Canon/AgenticDevelopment/Agent-Authority-Model.md` | covered | unassessed | WP07 |
| `oldcoots:docs/Authoritative/Canon/AgenticDevelopment/Delegation-Model.md` | covered | unassessed | WP07 |
| `oldcoots:docs/Authoritative/Canon/RepoManagement/Audit-Identity-Model.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Canon/RepoManagement/Authorization-Model.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/AccountLink/GitHub/Provider-Registration-And-Sign-In.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/AccountLink/GitHub/README.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/AccountLink/LinkedIn/Provider-Registration-And-Sign-In.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/AccountLink/LinkedIn/README.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/AccountLink/README.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/Auth/Provider-Auth-Failure-Matrix.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/Auth/README.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/Component-Contract-Map.md` | covered | revised | None for portable uptake |
| `oldcoots:docs/Authoritative/Identity/Domain-Taxonomy.md` | covered | revised | None for portable uptake |
| `oldcoots:docs/Authoritative/Identity/Modular-Component-Model.md` | covered | revised | None for portable uptake |
| `oldcoots:docs/Authoritative/Identity/Review/README.md` | covered | revised | None for portable uptake |
| `oldcoots:docs/Authoritative/Identity/Review/Review-Artifact-Format.md` | covered | revised | None for portable uptake |
| `oldcoots:docs/Authoritative/Identity/Review/Review-Case-Model.md` | covered | revised | None for portable uptake |
| `oldcoots:docs/Authoritative/Identity/SkeletonFlows/Case-Review-Flow.md` | covered | revised | None for portable uptake |
| `oldcoots:docs/Authoritative/Identity/SourceHost/GitHub/README.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/SourceHost/README.md` | covered | unassessed | WP10 |
| `oldcoots:docs/Authoritative/Identity/System-Model.md` | covered | revised | None for portable uptake |
| `context-atlas:docs/Authoritative/Canon/AgenticDevelopment/Agent-Authority-Model.md` | covered | unassessed | WP07 |
| `context-atlas:docs/Authoritative/Canon/AgenticDevelopment/Delegation-Model.md` | covered | unassessed | WP07 |
| `context-atlas:docs/Authoritative/Canon/RepoManagement/Audit-Identity-Model.md` | covered | unassessed | WP10 |
| `context-atlas:docs/Authoritative/Canon/RepoManagement/Authorization-Model.md` | covered | unassessed | WP10 |
| `simba:relation_to_craig_architecture.txt` | pending | unassessed | WP04, WP05 |
| `simba:models/models/party.py` | covered | revised | None for portable uptake |
| `simba:models/models/person_roles.py` | covered | revised | None for portable uptake |
| `simba:models/models/history.py` | covered | revised | None for portable uptake |
| `simba:activities/activities/creators/activity_creator.py` | covered | revised | None for portable uptake |
| `simba:models/models/activities/activity.py` | covered | revised | None for portable uptake |
| `simba:models/models/activities/consent.py` | covered | revised | None for portable uptake |
| `simba:uhg/uhg/permissions/controller.py` | covered | revised | None for portable uptake |
| `simba:permissions/permissions/checker.py` | covered | revised | None for portable uptake |
| `simba:permissions/permissions/models/checker.py` | covered | revised | None for portable uptake |
| `simba:permissions/permissions/models/healthcare_provider.py` | covered | revised | None for portable uptake |
| `simba:permissions/permissions/models/patient.py` | covered | revised | None for portable uptake |
| `simba:permissions/permissions/registry.py` | covered | revised | None for portable uptake |
| `simba:services/services/utils/current_user.py` | covered | revised | None for portable uptake |
| `simba:uhg/uhg/permissions/models.py` | covered | revised | None for portable uptake |
| `simba:services/services/impl/activity_service.py` | covered | unassessed | WP11 |
| `simba:commands/commands/activity.py` | covered | unassessed | WP11 |
| `simba:services/services/impl/party_service.py` | covered | unassessed | WP11 |
| `simba:uhg/uhg/permissions/permissions_checker.py` | covered | unassessed | WP11 |

Exact destinations and bounded reasons are in the [ledger](../Planning/initial-release-source-disposition.json). `covered` means actual scoped explanatory uptake; `pending` blocks whole-source completion. Source disposition is authoring coverage, not standards approval, runtime validation, or a completed comprehensive release.

### Provenance and author verification

All 25 Git tree/blob references were checked, including five distinct adjacent-canon content blobs represented by eight references. Read-cache text matches raw content decoded with UTF-8 BOM handling; raw fingerprints preserve the BOM where present. All 19 focal files matched their pinned hashes, and full collection membership/hash verification matched all 1,128 original manifest entries and its collection digest. No source ref was fetched, source file edited, original module imported/executed, provider contacted, or credential/control changed.

Environment: Python `3.14.2`, isolated environment, PyYAML `6.0.4`. Repository commands ran with `.venv/Scripts/python.exe`.

| Executed author check | Result |
| --- | --- |
| `tools/docs.py catalog` | Generated current metadata-derived navigation. |
| `tools/docs.py check` | PASS; 83 Markdown artifacts, including four native ontology templates. |
| `tools/docs.py sources` | PASS; 49 revised, two excluded, 339 unassessed; one WP05 portion remains pending. |
| `-m unittest discover -s tools -p "test_*.py"` | PASS; all 39 checker regressions. No checker implementation changed. |
| Original provenance/coverage preservation | PASS; all 390 identities, pins, membership, comparison fields, and prior non-WP05 assessments retained. Only 44 routed rows changed. |
| Source integrity | PASS; 25 Git tree/blob references, 22 distinct blobs, read-cache text with explicit BOM handling, and all 1,128 collection hashes/membership. |
| Reader independence | PASS; all 15 new reader guides/aids/examples contain no source-project names, study dependencies, external links, or absolute paths. |
| Separate-copy validation | PASS; document, source-ledger, and catalog-freshness checks on a copied repository without adjacent original source checkouts. |
| Primary input state | PASS; 100 primary repository files fingerprinted; current/copied bytes matched after validation. |
| Git whitespace | PASS for the staged assembled change, including new files. |

The examples were reasoned through for accepted/denied operations, actor/capacity/target substitution, missing/stale/unavailable evidence, expiry endpoints, queue-versus-effect authority, revocation races, evidence failure, unknown provider outcome, delegated scope, independent review, and changed revisions after approval. Cross-example membership continuity and the example-specific half-open grant expiry were reconciled. These are unexecuted acceptance cases. No runtime authentication, authorization, provider, privilege, cache invalidation, revocation, audit persistence, or host-control test was executed. No independent security/architectural review or agent adherence trial is claimed.

The [checked-input manifest](identity-authority-check-inputs.json) records primary repository paths and raw-byte fingerprints at the base revision. This review and that manifest are excluded to avoid self-reference; final structural checking includes this review and its links. Earlier reviews/manifests retain their historical input scope. Line-ending conversion can change raw hashes without changing document meaning.

## Notes Or Findings

WP05 explanatory authoring and scoped reconciliation are implemented. Relevant independent security/architectural review, candidate dispositions, wider provider/agent/repository policies, agent adherence trials, and release readiness remain open. Example tables were reasoned through, not executed as authentication/authorization/privilege/revocation or audit-storage tests. Documentation checks cannot prove a real endpoint or provider enforces the stated policy.

## Related Artifacts

- [Authority routes](../Authoritative/Canon/IdentityAndAuthority/README.md)
- [Contributor owner](../Authoritative/Canon/AgenticDevelopment/contributor-authority.md)
- [Repository operation owner](../Authoritative/Canon/RepoManagement/operation-authority.md)
- [Candidate decisions](../Planning/authority-guarantee-candidates.md)
- [Source ledger](../Planning/initial-release-source-disposition.json)
- [Source witness](identity-authority-source-inputs.json)
- [Checked inputs](identity-authority-check-inputs.json)
- [Current status](../Planning/buildout-status.md)
