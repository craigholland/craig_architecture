---
id: craig-architecture-domain-participants-and-relationships
title: Participants, Capacities, and Relationships
summary: Explains contextual participation, eligibility, meaningful associations,
  and representation choices.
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
- domain-modeling
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- identity-and-values.md
- temporal-meaning.md
supersedes: []
---

# Participants, Capacities, and Relationships

## Purpose

Represent who or what participates, in which capacity, and what a relationship means without fixing one hierarchy for every project.

## Scope

Use when participants have changing or concurrent capacities, or when a relationship affects business behavior. The [core](../../Identity/core-profile-obligations.md) requires distinguishing identity/capacity and meaningful association semantics when those concerns exist.

## Binding Decisions

### Separate the questions

| Question | Meaning | Possible representation |
| --- | --- | --- |
| Which continuing participant? | Identity independent of its current name or capacity. | Separate person/organization models, a reference, or a shared participant abstraction if consumers need it. |
| What kind of participation? | A capacity such as maintainer, requester, or customer in a stated context. | A named parameter, enum, capability value, record, or subtype. |
| Who occupies it, where and when? | A concrete participation or assignment with eligibility and scope. | An association, scoped membership, identified assignment, or fields on the owning work item. |
| Who is acting now? | The principal and selected acting context for this operation. | An explicit application input translated from a trusted boundary. |
| Is this operation permitted? | The governing decision given evidence, resource, operation, and policy. | A policy decision or inward capability consumed by the use case. |

Some projects need only the first question. Others need all five. A role label alone does not answer them all. A person may hold several capacities; some combinations may be ineligible. An organization need not be a person subtype, and a participant model need not be an authorization account.

### Model the association when its meaning warrants it

A simple pair or set membership is enough if existence is its only meaning. Give an association explicit attributes or behavior when facts such as scope, employee number, responsibility, sequence, approval, or effective period affect decisions. Give it identity when repeated associations between the same endpoints must be distinguished or referenced through change.

Define direction, endpoint kinds, cardinality, duplicate meaning, eligibility, and lifecycle only as the domain needs them. A membership can continue while a job title changes; a renewed appointment can instead be a new relationship. Neither composite keys nor surrogate keys decide that business question by themselves.

Use composition when capacities vary independently. Inheritance can fit genuinely substitutable behavior with compatible invariants; it is a poor default for every relationship, permission, or changing status. Tagged variants or separate models can express distinct cases without a base class. Splitting a role definition from its occupation can help when definitions are independently governed; a fixed small enum can suffice otherwise.

### Make acting context explicit

Application coordination obtains or validates the acting context and supplies the facts needed by inner decisions through defined boundaries. Avoid hidden reliance on an ORM session, thread-local current user, or transport token inside domain reasoning. A trusted boundary still needs a declared contract; user-supplied identifiers are not proof that the caller may act for them.

Business participation and authorization can draw on the same facts while retaining distinct ownership. Preserve important evidence and time meaning where decisions depend on them. Authority freshness, revocation, system bypass, and delegation policies require their own explicit semantics; this guide does not select one universal policy.

## Constraints

Choose examples and checks for invalid endpoints, ineligible combinations, expired or future relationships, and missing acting context when applicable. Do not infer authorization from class membership or successful lookup alone.

## Non-Goals

No universal Party, RoleAssignment, ExecutionBinding, account hierarchy, permission registry, or mandatory temporal membership is prescribed.

## Related Artifacts

- [Domain route](README.md)
- [Identity and values](identity-and-values.md)
- [Temporal meaning](temporal-meaning.md)
- [Relationship example](../../../../examples/domain-identity-and-history.md)
