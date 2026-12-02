---
id: craig-architecture-domain-temporal-meaning
title: Temporal Meaning and Correction
summary: Distinguishes effective time, recorded time, revisions, correction, and preservation
  when history affects decisions.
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
- invariants-and-aggregates.md
supersedes: []
---

# Temporal Meaning and Correction

## Purpose

Make historical answers and corrections understandable when time changes domain meaning.

## Scope

Use when past facts, planned changes, or retrospective corrections affect behavior. The [core](../../Identity/core-profile-obligations.md) requires defining consequential effective periods, replacement, correction, and preservation requirements. It does not require a temporal database or two time axes for every field.

## Binding Decisions

### Ask which time the question means

**Effective time** is when a fact applies in the domain. **Recorded time** is when the system learned or recorded a version of that fact. Observation time, import time, and decision time can differ from both. Name the distinctions an operation needs, including precision, time zone, and whether a date is a calendar date or an instant.

For an interval, define included endpoints, open or unknown bounds, future facts, and selection at an as-of time. Half-open `[start, end)` is one useful choice; it is not a universal requirement. An absent end can mean continuing indefinitely, unknown, or not supplied. Those meanings need not be interchangeable. Selecting only records with no end date can mishandle future facts and facts valid at an earlier as-of time.

### Separate changes in the world from corrections

A replacement can say a new characteristic applies from a later effective time. A correction can say an earlier claim was wrong. A revision identifies a content version; an audit entry describes an operation; an event records an occurrence. None automatically supplies all the others' semantics.

| Need | Proportionate choice | Limit to explain |
| --- | --- | --- |
| Only the current answer matters | Replace a current value under the owning rules. | Earlier answers may be unavailable. |
| The domain needs past effective values | Store periods or dated facts. | Decide overlap, gaps, cardinality, and backdating policy. |
| Explain what was known for an earlier decision | Preserve referenced evidence or recorded versions. | An update timestamp alone cannot reconstruct overwritten claims. |
| Answer both effective-as-of and known-as-of queries | Use a two-time representation with correction lineage. | Define version selection and ensure the implementation preserves it. |
| Explain who changed data | Keep an appropriate audit record. | An operation log is not automatically an effective-time model. |

The domain decides whether multiple concurrent facts are valid, forbidden, or prioritized. A single-active-name invariant is not a universal rule for every kind of name. If non-overlap or single-current constraints matter, identify the actual enforcement boundary and a competing-write check; two date columns do not enforce them.

### Preserve what consequential decisions need

State whether correction replaces, supersedes, retracts, or supplements a claim, and what earlier evidence remains available. Decide separately whether an earlier decision is revisited. Corrected knowledge does not by itself define the legal, business, or authorization effect on actions already taken.

Supply the relevant clock or as-of time through a defined input. Check endpoint equality, open and future periods, backdated correction, ambiguous overlaps, and the difference between current knowledge and knowledge at decision time. The [worked example](../../../../examples/domain-identity-and-history.md) specifies a selective two-time policy and expected answers without prescribing it for every adopter.

## Constraints

Distinguish chosen semantic requirements from demonstrated persistence guarantees. Append-only storage, event sourcing, immutable closure, retention periods, and global authority revalidation are additional choices requiring suitable governance and evidence.

## Non-Goals

No universal bitemporal framework, immutable history base, clock API, database schema, or retention policy is required.

## Related Artifacts

- [Domain route](README.md)
- [Behavior and state](../Architecture/behavior-and-state.md)
- [History example](../../../../examples/domain-identity-and-history.md)
