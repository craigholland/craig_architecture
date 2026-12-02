---
id: craig-architecture-domain-history-example
title: Membership Identity and Correction
summary: Demonstrates continuity, contextual capacity, a meaningful relationship,
  and selective two-time queries.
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
- example
- domain-modeling
- identity
- history
related:
- ../docs/Authoritative/Canon/DomainModeling/identity-and-values.md
- ../docs/Authoritative/Canon/DomainModeling/participants-and-relationships.md
- ../docs/Authoritative/Canon/DomainModeling/temporal-meaning.md
supersedes: []
---

# Membership Identity and Correction

## Purpose

Show identity, participation, and historical correction with explicit expected answers and several valid implementation choices.

## Scope

An illustrative maintenance organization. These are example policies, not universal storage or authority requirements. The [participant](../docs/Authoritative/Canon/DomainModeling/participants-and-relationships.md) and [temporal](../docs/Authoritative/Canon/DomainModeling/temporal-meaning.md) guides explain the reusable concepts. No persistence engine or authorization service is executed here.

## Binding Decisions

### Concepts and local policy

`PersonId P-17` identifies Alex independently of display name. `OrganizationId O-4` identifies an organization independently of its staff. The capacity `maintainer` describes participation in that organization; it is not Alex's identity or a universal permission grant.

Membership `M-8` relates P-17 to O-4 in that capacity, with an employee number and an effective period. Membership has identity because it is referenced by assignments and can be corrected. Renewed engagements get a new membership identity. Display-name changes preserve person identity; changing organizations does not mutate O-4 into another organization.

For this example only, an organization permits at most one effective membership of this capacity per person at an instant. Periods use UTC instants and half-open endpoints. A missing end means indefinitely continuing. Future starts are not current merely because the end is absent. A real implementation must enforce the chosen cardinality under competing writes.

### Correct a consequential claim

The organization needs both the current best answer about a past date and the evidence available for an earlier decision. It therefore preserves versions of membership assertions with effective time and recorded time. All dates below mean midnight UTC in 2027.

| Assertion | Effective interval | Recorded at | Relationship |
| --- | --- | --- | --- |
| F1 | `[Jan 1, Feb 1)` | Jan 2 | Initial assertion about M-8. |
| F2 | `[Jan 1, Jan 20)` | Jan 25 | Corrects and supersedes F1 for current knowledge. F1 remains available. |

F1 and F2 are versions of the same membership claim, not two concurrently applicable memberships. To answer an as-of query in this example, select the latest version recorded by the supplied known-as-of instant, then test the effective instant against its interval. Before Jan 2 the answer is **unknown**, not a claim that no membership existed. Supersession and retraction need distinct encodings if both operations are supported.

| Effective as of | Known as of | Expected answer |
| --- | --- | --- |
| Jan 24 | Jan 24 | Active under F1. |
| Jan 24 | Jan 26 | Inactive under corrected F2. |
| Jan 19 | Jan 26 | Active under F2. |
| Jan 20 | Jan 26 | Inactive at the excluded endpoint. |
| Jan 1 | Jan 1 | Unknown: no version had been recorded. |

An assignment made on Jan 24 can reference F1 and its decision inputs. F2 changes the current historical answer. Whether the earlier assignment must be reconsidered belongs to an explicit authority/business policy; the correction does not automatically void it.

### Representation alternatives

A small project needing only current membership could use a record with a current period. A project needing effective history could keep dated records. This example additionally needs recorded versions and supersession. Separate tables, immutable records, or a versioned document can represent those semantics if the actual implementation preserves them. Neither a shared History base nor class inheritance is required.

### Verification expectations

Check the table's answers, a future open-ended membership, rename continuity, ineligible endpoint types, and competing duplicate memberships. Pure selection checks can establish query rules. Storage/concurrency checks must separately establish preservation and cardinality. Authorization tests must exercise the chosen authority policy rather than assume membership alone grants access.

## Constraints

This walkthrough supplies reasoning cases, not runnable domain tests, retention guarantees, independent review, or proof of an adapter's behavior. Creation/update timestamps alone cannot reproduce the two-time answers after overwriting F1.

## Non-Goals

No mandatory membership model, global bitemporal framework, or retrospective authorization policy is adopted.

## Related Artifacts

- [Identity and values](../docs/Authoritative/Canon/DomainModeling/identity-and-values.md)
- [Participants and relationships](../docs/Authoritative/Canon/DomainModeling/participants-and-relationships.md)
- [Temporal meaning](../docs/Authoritative/Canon/DomainModeling/temporal-meaning.md)
