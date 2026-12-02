---
id: craig-architecture-persistence-temporal-storage-and-correction
title: Temporal Storage, Correction, and Preservation
summary: Connects domain time and correction policies to stored versions, constraints,
  evidence, and recovery limits.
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
- persistence
- state
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- ../DomainModeling/temporal-meaning.md
- ../../../../examples/domain-identity-and-history.md
supersedes: []
---

# Temporal Storage, Correction, and Preservation

## Purpose

Store enough meaning to answer the historical questions a project promises without treating timestamp fields as a complete temporal design.

## Scope

Use when history or corrections affect behavior. The [domain time guide](../DomainModeling/temporal-meaning.md) owns effective/recorded-time vocabulary. The [core](../../Identity/core-profile-obligations.md) requires explicit periods, replacement, correction, and preservation when consequential history exists.

## Binding Decisions

### Translate the required answers into storage

Start with a question: current value, effective-as-of value, what was known for an earlier decision, or exact earlier output. These require different retained inputs. Effective time describes when a fact applies; recorded time describes when a version was learned. An update timestamp cannot reconstruct overwritten versions. An audit log of operations may lack the full facts or rules needed to replay a decision.

Choose periods, versioned assertions, evidence references, snapshots, or another representation meeting the needed answers. A current-only field is adequate when historical reconstruction is not promised. Two-time storage is useful when both effective-as-of and known-as-of answers matter; it is not required for every characteristic.

### Preserve chosen invariants under actual writes

Specify endpoint inclusion, time zone/precision, unknown/open bounds, future facts, gaps, overlaps, and cardinality according to the domain. Identify which construction/import/update/repair paths preserve them. If single-current or non-overlap is required, the actual concurrency boundary must prevent competing writes from violating it.

An index permitting at most one open-ended record can support a local invariant. It does not by itself prevent overlap among closed periods, ensure a valid start/end ordering, exclude future facts from a current lookup, or preserve past recorded versions. Nullable ownership fields can also change a constraint's effective scope. Test the actual invariant rather than infer it from the existence of an index.

### Correct claims deliberately

Distinguish changing the world from correcting an earlier assertion. Define whether a correction replaces, supersedes, retracts, or supplements a version. Preserve the relationship between versions when earlier answers depend on it. A revision reference used by a consequential decision must remain interpretable to the extent promised by the project's preservation policy.

Choose retention, deletion/redaction, and evidence access with the relevant domain and authority owners. Do not promise both unrestricted deletion and complete reconstruction of the same removed facts without explaining the limitation. A correction does not automatically undo earlier decisions or external effects; reconsideration belongs to an explicit governing policy.

### Verify the answers and their limits

Use cases for exact endpoints, future open periods, simultaneous corrections, missing evidence, supersession, and effective/recorded-time distinctions as applicable. Verify persistence retrieval after restart and important competing-write constraints against the real store. The [membership example](../../../../examples/domain-identity-and-history.md) supplies expected two-time answers; it is not an executed storage implementation.

## Constraints

History tables, frozen records, creation dates, and event names do not establish immutability, provenance completeness, correction integrity, or retrospective authority validity. Stronger preservation guarantees require deliberate adoption and evidence.

## Non-Goals

No common History base, append-only database, global bitemporal model, automatic revalidation, or universal retention duration is prescribed.

## Related Artifacts

- [Persistence route](README.md)
- [Domain time meaning](../DomainModeling/temporal-meaning.md)
- [Membership example](../../../../examples/domain-identity-and-history.md)
