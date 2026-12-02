---
id: craig-architecture-authority-resource-scope-and-relationships
title: Resource Scope and Relationship Authority
summary: Explains contextual grants, tenant and target boundaries, relationship traversal,
  visibility, and disclosure.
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
- identity
- authority
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- ../DomainModeling/participants-and-relationships.md
- ../../../../examples/authority-change-during-work.md
supersedes: []
---

# Resource Scope and Relationship Authority

## Purpose

Keep permission attached to the relevant operation and resource scope as relationships and ownership change.

## Scope

Use when access depends on ownership, membership, assignment, organization, or another meaningful association. The [core](../../Identity/core-profile-obligations.md) requires explicit participation, relationship meaning, authority, and relevant invariant/consistency guarantees.

## Binding Decisions

### Bind meaning to a target

A grant or policy basis can be specific to a resource, organization, tenant, operation family, data category, revision, time, or purpose. State the dimensions that matter. An actor may read one report but not another, administer one organization but not its sibling, or submit work without publishing it.

Do not infer update or delegation authority merely from visibility, data ownership labels, or a relationship's existence. A policy can explicitly permit public reads, owner edits, or parent-organization administration; each has a different scope. Read, create, modify, approve, disclose, and publish are separate operations where their consequences differ.

### Explain relationship traversal

Identify endpoints, direction, cardinality, lifecycle, and effective context needed by the rule. If an organization hierarchy expands scope to descendants, say whether the rule includes newly added descendants, removed descendants, cycles, or stale hierarchy observations. If membership is necessary but not sufficient, name the additional evidence.

An assignment may confer authority only for a particular work item and only while active. A person can occupy several capacities without pooling all of their permissions into whichever role was requested. Selecting a capacity needs the declared eligibility/binding semantics. Simple references, records, sets, or identified associations can implement these meanings without a universal role/relationship hierarchy.

### Distinguish source access from downstream use

Permission to fetch content does not automatically cover a later action on it. A review/intake service can need evidence that someone may authorize the submitted scope. Publication can additionally depend on output approval, consent, recipient, and visibility policy. Provider-level read access and local product permission answer different questions.

Derived pages, search results, exports, notices, and background processing can disclose the same facts through different surfaces. Identify which owner supplies visibility decisions and whether derived/cached copies remain usable after permission changes. A view's data freshness is separate from the freshness of evidence permitting disclosure.

## Constraints

Cross-owner access decisions rely on public contracts with declared evidence and consistency limits. A single database join does not establish current authority or a cross-component lock. Test target substitution, sibling/other-tenant resources, revoked relationships, and alternate entry paths where relevant.

## Non-Goals

No universal tenant schema, inheritance of organization permissions, owner/admin threshold, public-content policy, or resource grant class is prescribed.

## Related Artifacts

- [Authority route](README.md)
- [Domain relationships](../DomainModeling/participants-and-relationships.md)
- [Authority change case](../../../../examples/authority-change-during-work.md)
