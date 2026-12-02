---
id: craig-architecture-components-and-contracts
title: Components and Contracts
summary: Explains logical component ownership, public contracts, shared capabilities, and their mapping to implementation.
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
- architecture
- components
- contracts
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- boundaries-and-composition.md
- behavior-and-state.md
- ../../../../templates/component-contract-map.md
- ../../../../examples/component-contract-map.md
supersedes: []
---

# Components and Contracts

## Purpose

Make a system's ownership and integration boundaries understandable before they become accidental coupling.

## Scope

Application guidance for clear domain ownership, inward dependencies, explicit external capabilities, local contracts, and bounded work in the approved [core](../../Identity/core-profile-obligations.md). The mapping technique is an authoring aid, not a mandatory universal schema.

## Binding Decisions

### A component is a responsibility boundary

A logical component owns a coherent capability, its meaning, and its public behavior. A module is a code organization unit; a package is a language/distribution unit; a deployment unit runs or ships together. A component may span several modules or live with others in one deployable application.

A modular monolith is one deployment with deliberate internal boundaries. Separate services can also preserve component ownership, while adding network, identity, failure, and consistency concerns. Choose deployment from the project's constraints. Neither one process nor several processes establishes architectural correctness by itself.

### Connect product meaning to implementation

Start with the product or system outcome, then identify the capability that owns each rule and authoritative state. Give meaningful concepts consistent names across requirements, code, contracts, and checks. Language-native spellings can differ when the mapping remains clear. Dot-separated names, class names, record shapes, and folder names are project choices.

Distinguish a work object's lifecycle from associated evidence, produced content, delivery attempts, and views when their meanings differ. Association does not transfer ownership. A notification referencing a reservation does not become the owner of reservation state.

A product actor's role concerns actions in that product. Contributor authority concerns editing, review, merge, or release operations. Keep the meanings and decision owners clear in their own scopes; neither a role name nor a product credential supplies unrelated repository authority.

### Define the public boundary

A public contract describes the inputs a consumer may supply, relevant preconditions, results, failures, side effects, and guarantees it may rely on. An intended public query or application operation is different from a convenient import into another component's private model or storage.

When consuming another component, use its intended public contract or an explicit consumer-owned capability with boundary translation. A bridge can implement the consumer's port and call the provider component's public operation. This allows each side to keep its own vocabulary. A port is useful when the capability needs that seam; it is not a demand to wrap every local function.

Treat types and errors crossing the boundary deliberately. A provider payload, database row, UI state object, and domain concept are not interchangeable merely because their fields resemble each other.

### Map the assumptions that matter

| Surface | Questions to record |
| --- | --- |
| Ownership | What meaning and state does this component own? What does it merely reference? |
| Public behavior | Which commands, queries, events, or other contracts are intended for consumers? |
| Dependencies | Which owned capabilities does it consume? Where are implementations selected? |
| State and effects | Which state is canonical or derived? What consistency, freshness, or publication behavior is actually promised? |
| Implementation | Which current code, delivery, storage, and presentation surfaces realize the boundary? |
| Governance | Which local contract and accountable owner govern changes? |
| Evidence | Which behavior, substitution, failure, or integration checks support the contract? |

Use a concise table for a small system. Add detail as real dependencies and consequences warrant it. The [map aid](../../../../templates/component-contract-map.md) and [worked example](../../../../examples/component-contract-map.md) supply complete starting points.

### Shared capability ownership

Sharing can mean common vocabulary, a generic mechanism, a fixture, or reusable tooling. Give the shared concern an explicit owner and actual consumers. Keep app-specific policy with its domain owner when a shared mechanism is used to evaluate it.

Two callers wanting similar code is a reason to investigate, not proof that their meanings are identical. A broad `common` package that imports app internals can conceal both responsibility and dependency direction. Reusing one stable owner or a narrow contract can be clearer than merging domain policies.

### Journey and implementation views

A screen can compose several capabilities. A backend component should not change ownership whenever screen navigation changes. Trace the journey to the actual operations and owners. Record current code paths and real public surfaces rather than presenting an aspirational package tree as implemented architecture.

An early end-to-end slice can use local identity fixtures, in-memory adapters, or manual outer composition when appropriate to its assignment. State the simplification and what it proves. A fixture does not establish production authority, durability, provider integration, or required publication guarantees.

## Constraints

Logical source dependencies still follow the approved inward rule. Runtime interaction or membership in one repository does not permit imports of private implementation details. Cross-component coordination does not automatically form one transaction; record the chosen semantics when coordinated state matters. Stronger universal transaction, outbox, recovery, or authority prescriptions require their governing decision.

## Non-Goals

No fixed component catalog, product role roster, mandatory monolith, service extraction schedule, shared-layer directory, or provider-specific model is imposed.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Boundaries and composition](boundaries-and-composition.md)
- [Behavior and state](behavior-and-state.md)
- [Map aid](../../../../templates/component-contract-map.md)
- [Worked component map](../../../../examples/component-contract-map.md)
