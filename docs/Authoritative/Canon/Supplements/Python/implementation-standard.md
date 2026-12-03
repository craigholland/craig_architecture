---
id: craig-architecture-docs-authoritative-canon-supplements-python-implementation-standard
title: Python Ownership, Imports and Documentation Standard
summary: Define the applicable Python requirements for native types, application errors,
  capability contracts and code documentation.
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
- packages-and-contracts.md
- models-wiring-and-tests.md
- ../../DomainModeling/semantic-type-ownership.md
- ../../../../../examples/python/README.md
supersedes: []
---

# Python Ownership, Imports and Documentation Standard

## Purpose

Define the applicable Python requirements for native types, application errors, capability contracts and code documentation.

## Scope

An explicitly selected Python implementation standard for the covered active production code and tests. Record its document ID, immutable guide revision, covered source areas and directory/package bindings in the project adoption record/local contract. It is additional to the unchanged language-independent core; merely using Python does not select every technology supplement or unrelated standard.

## Binding Decisions

### Native type ownership

Apply [semantic ownership](../../DomainModeling/semantic-type-ownership.md): reusable native application classes/dataclasses/enums belong to the domain. Application input/output validation models belong to services; ORM rows and SDK payloads remain at infrastructure boundaries. Exclusively private execution state may stay local when it has no independent application meaning. Decorator choice and exploratory maturity do not waive ownership.

### Central domain-owned application errors

All application-defined exception classes in the selected scope belong in one discoverable domain-owned errors area. Group them into cohesive modules/subpackages by application concept and responsibility. Use descriptive names and document when each is raised; keep the classes framework/infrastructure independent. The project chooses its actual path, which need not be literally `domain/errors/`.

Native Python, framework and third-party exceptions can originate in their appropriate implementation layers. Translate external failures at the boundary when the consuming application contract needs an application failure. Preserve known rejection, known storage failure and unknown commit outcome distinctions. Do not make an unnecessary inheritance hierarchy or generic exception framework; centralized ownership does not mean one undifferentiated errors file forever.

### Consolidated consuming-application contracts

All application-defined `typing.Protocol` classes in the selected scope belong in a cohesive application-owned contracts area. Organize by responsibility/subject, make the actual consuming owner clear, and bind its concrete directory in the project. Services depend on those contracts, infrastructure implements them, and outer composition injects the implementations. Consolidation makes ownership, related failures, discovery and AI-assisted review consistent; it does not move ownership outward or require interfaces merely to fill a directory.

Prefer narrow capability Protocols. Retain ABCs when shared behavior or nominal semantics provides actual value. Do not add runtime protocol inspection without a real requirement; structural member checks do not establish semantic substitution. Document capability behavior, arguments/results, absence, errors, side effects and guarantees on both Protocol and relevant methods. Private execution state is not an exemption for application-defined Protocol/exception classes.

### Absolute imports in production and tests

Use absolute imports under the project's existing declared package namespace in all active production code and tests, including export modules and same-package imports. Leading-dot relative imports are prohibited. This makes source direction and ownership discoverable. Preserve the namespace and packaging arrangement; changing import spelling does not authorize packaging changes, a namespace migration or `PYTHONPATH` workarounds. Normal declared package installation remains a separate existing project prerequisite.

### Google-style production docstrings

Meaningful, consistent Google-style docstrings are required throughout active production code. Start with purpose; use `Args:`, `Returns:`, `Yields:`, `Raises:` and `Attributes:` only where relevant. Explain actual responsibility/boundary, dependencies, initialization, side effects and behavioral guarantees in proportion to significance. Do not merely restate a name or annotation, invent validation, or include every possible section mechanically.

| Element | Meaning to document |
| --- | --- |
| Module and package export module | Purpose, responsibility, relevant architectural boundary and import side effects. |
| Class | Semantic owner, responsibilities and important constraints. |
| Explicit constructor | Dependencies, initialization behavior and relevant side effects. |
| Public method/function | Purpose, inputs/results, failure conditions, effects and guarantees as applicable. |
| Private method/helper | Purpose, assumptions and non-obvious behavior; short can be sufficient. |
| Property | Value meaning, units/constraints and relevant effects. |
| Protocol and its methods | Capability, consuming ownership, implementation expectations, results/failures/guarantees. |
| Dataclass | Application meaning and significant field semantics, including identity and units where relevant. |
| Exception class | Failure meaning and conditions that raise it; constructor arguments/flags when present. |

Generated dataclass methods need no redundant handwritten replacements. Document the class and significant fields instead. Tests require the import convention; test-method docstrings are not newly made mandatory by this production-documentation requirement.

```python
# In a domain-owned model module; identity is supplied, not inferred by the decorator.
@dataclass(frozen=True)
class Request:
    """A continuing request independent of its current status.

    Attributes:
        uid: Permanent identity supplied by creation or rehydration.
        reference: Natural business reference, distinct from the primary uid.
    """
    uid: UUID
    reference: str
```

```python
# In the consuming application's contracts area.
class RequestStore(Protocol):
    """Load native requests without committing the caller's shared work."""

    def load(self, uid: UUID) -> Request:
        """Return the current native request.

        Args:
            uid: Permanent request identity in the adopted scope.

        Returns:
            A native value, not a lazy ORM object.

        Raises:
            RequestNotFound: No request has this identity.
            PersistenceFailure: The storage operation failed.
        """
        ...
```

The [runnable fixture](../../../../../examples/python/README.md) supplies complete module/export, constructor, method/function, private-helper, property, dataclass, exception and Protocol examples with actual tests. These excerpts illustrate documentation shape; they are not a shared required model.

### Verification and deviations

Inspect real semantic owners and consumers. Use focused import/definition/docstring checks as supporting evidence, then review the content and actual behavior. A present docstring is not proof of meaningful documentation, nor is folder placement semantic proof. Record actual active-code gaps and migration scope rather than silently treating old code as compliant. Applicable departures follow the existing project-owner deviation policy; no exception to core is created by this standard.

## Constraints

No change to the approved core/profile mapping or collection version policy. Implementation compliance and standards approval remain distinct; explicit scope and actual checks govern claims.

## Non-Goals

No fixed interpreter version, namespace, directory names, universal model hierarchy, lint/type/test tool baseline, mandatory ORM, runtime Protocol inspection or new packaging requirement.

## Related Artifacts

- [README](README.md)
- [packages-and-contracts](packages-and-contracts.md)
- [models-wiring-and-tests](models-wiring-and-tests.md)
- [semantic-type-ownership](../../DomainModeling/semantic-type-ownership.md)
- [README](../../../../../examples/python/README.md)
