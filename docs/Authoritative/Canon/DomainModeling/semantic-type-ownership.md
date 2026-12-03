---
id: craig-architecture-docs-authoritative-canon-domainmodeling-semantic-type-ownership
title: Semantic Ownership of Native Application Types
summary: Place reusable native application concepts with their domain meaning rather
  than their syntax or first caller.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- architecture
- applicability
- implementation-standard
related:
- README.md
- behavior-and-construction.md
- ../Supplements/Python/implementation-standard.md
supersedes: []
---

# Semantic Ownership of Native Application Types

## Purpose

Place reusable native application concepts with their domain meaning rather than their syntax or first caller.

## Scope

Application of the approved core's concept/rule ownership and inward dependency direction. This guidance does not add a universal model hierarchy or package tree. The selected Python standard supplies language-specific errors/contracts/import/documentation rules.

## Binding Decisions

### Choose the owner by meaning and consumers

Reusable, framework-independent application types belong to the domain. This includes entities, values, application dataclasses, enumerations and other native representations of meaningful application concepts. Organize by cohesive responsibility and subject matter. A decorator, compiler construct or current module does not establish ownership.

| Type category | Owner and boundary |
| --- | --- |
| Reusable native application concept | Domain, even if its subject is a provider or its first consumer is one service. |
| Application input/output validation model | Application services; it validates/represents a use-case exchange shape and maps to/from native concepts. |
| Persistent record or ORM representation | Infrastructure, with explicit native/domain mapping. |
| Raw provider payload or SDK-specific structure | Adapter/infrastructure; translate before inward reasoning. |
| Exclusively private execution state | Its owning implementation, when no independent reusable application concept is created. |

A Pydantic service model does not become domain-owned because it has fields resembling a domain object. An ORM class does not become a native domain type because it carries a business name. Conversely, a framework-independent application observation does not remain infrastructure-owned merely because it describes a provider result. Follow its meaning and consumers.

In the [reservation seam](../Architecture/boundaries-and-composition.md#an-illustrative-boundary), the interval and its validity rule are native domain concepts. An incoming request's field names belong to delivery; a service input model can validate the use-case exchange without owning the interval's meaning. The adapter maps database rows, and a cursor used only while decoding those rows stays private. If a decode result becomes a reusable application observation, reassess its owner instead of promoting the cursor or copying the business rule.

### Bound the private-state exception

A local parser cursor, adapter buffer or exclusively internal execution flag can remain private to its implementation. A named request state, reusable selection result, participation value or application enumeration cannot remain arbitrarily in a service/adapter by being called temporary or implemented as a dataclass. Exploration preserves semantic ownership from the outset while allowing the domain module's internal decomposition to evolve.

For consequential placement, inspect actual callers/imports, public contracts and rule ownership. Record the concept and consumers, whether it is application meaning or private execution state, the chosen owner and the translation boundary. A short explanation in the local contract suffices. Do not duplicate a shared concept simply to avoid relocating its owner.

### Apply language-specific organization deliberately

The [Python implementation standard](../Supplements/Python/implementation-standard.md) requires centralized domain-owned application exceptions and a cohesive consuming-application contracts area. Its exception/Protocol organization rules are not waived by labeling a class private. Exact directories remain project bindings. Other languages retain the same semantic ownership reasoning through their selected implementation conventions.

### Verify the placement

Inspect imports and actual consumers, not only folder names. Exercise native behavior without ORM/transport setup, boundary translation, and failure vocabulary where applicable. An AST can detect misplaced definitions or prohibited imports in a bounded fixture, but cannot prove semantic meaning for arbitrary projects.

## Constraints

Shared native meaning must not depend on a framework/provider just to obtain its type. A private-state exception cannot become a loophole for reusable concepts. Preserve the existing core and project-specific vocabulary.

## Non-Goals

No common base class, prescribed directory names, interface per type, duplicated transport model for every value, or runtime framework.

## Related Artifacts

- [README](README.md)
- [behavior-and-construction](behavior-and-construction.md)
- [implementation-standard](../Supplements/Python/implementation-standard.md)
