---
id: craig-architecture-dace-04-portable-canon-change-map
title: DACE-04 Portable Canon Change Map
summary: Map the targeted decision-route edits to existing owners and retained safeguards.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [dace, canon, verification]
related:
- dace-07-consolidation-analysis.md
- ../Planning/dace-g2-execution.md
supersedes: []
---

# DACE-04 Portable Canon Change Map

## Context

Author change map for [Issue #12](https://github.com/craigholland/craig_architecture/issues/12), based on main `2d88ca72c5a68d79ebf4ce13c5f90143bab6be6a`. It applies the [semantic-owner analysis](dace-07-consolidation-analysis.md#semantic-overlaps-worth-addressing) without changing that analysis's frozen subject. The follow-up implements only proposal A/H01 from the [exact G3 proposal](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7392917356), as approved in [Craig's decision record](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7393100823). Proposal B/H13 belongs to Issue #13 and is not implemented here.

## Content

| Changed owner section | Useful next action | Retained safeguard |
| --- | --- | --- |
| [Architecture entry](../Authoritative/Canon/Architecture/README.md#read-by-decision) | Start a small storage change at the concrete reservation seam; follow the booking map if exclusivity matters. | The inward source arrows and the check-then-save concurrency warning stay in the [boundary owner](../Authoritative/Canon/Architecture/boundaries-and-composition.md#an-illustrative-boundary). Applicable core obligations still apply. |
| [Domain modeling entry](../Authoritative/Canon/DomainModeling/README.md#start-from-the-decision) and [type placement](../Authoritative/Canon/DomainModeling/semantic-type-ownership.md#choose-the-owner-by-meaning-and-consumers) | Distinguish accepted work, output and effect; trace a reservation interval through delivery, service validation, domain and storage. | Existing participants, capacities, associations, history, transition rules and private-state exception stay local to their actual owners. Selected Python organization is unchanged. |
| [Persistence entry](../Authoritative/Canon/Persistence/README.md#choose-the-relevant-route) and [schema evolution](../Authoritative/Canon/Persistence/schema-evolution.md#review-the-semantic-delta) | Separate authority from refresh, route lost commit responses to reconciliation, distinguish transaction selection, and check retained UUIDs at a rename. | Keep the shared-transaction paragraph, selected UUIDv4 rules, rollback-only behavior, read-only cleanup and commit uncertainty unchanged. A fixture rename is not a broader portability claim. |
| [Authority entry](../Authoritative/Canon/IdentityAndAuthority/README.md#start-with-one-allowed-and-one-rejected-operation) | Follow the counterfactual that changed: target, evidence or accountability. | Authentication is not a grant; denial, uncertainty and attribution remain distinct. No shared freshness limit or provider policy is introduced. |
| [Projection recovery limits](../Authoritative/Canon/Persistence/state-ownership-and-projections.md#state-recovery-limits-honestly) | Prefer recreating intended current output from available authoritative inputs and declared transformations where practical; retain the inputs required by the chosen recovery promise. | Account for external observations, retention costs or lossy transformations. State the chosen refresh, reconciliation or recovery boundary without adding a core rule, universal full-rebuild guarantee, historical reproducibility or blanket retention. Existing recovery limits remain intact. |

## Notes Or Findings

No edit to the Storage Contracts shared-transaction paragraph or to its selected-standard scope: the semantic strength of its opening sentence remains for the governing owner to settle. Existing examples, other deeper guidance, prior evidence and the source ledger are unchanged. This map records author inspection, not a timed reading result, replay of a frozen trial or independent adjudication.

## Related Artifacts

- [DACE-07 consolidation analysis](dace-07-consolidation-analysis.md)
- [DACE execution and authority](../Planning/dace-g2-execution.md)
- [Issue #12 assignment](https://github.com/craigholland/craig_architecture/issues/12#issuecomment-7392961375)
