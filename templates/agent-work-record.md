---
id: craig-architecture-templates-agent-work-record
title: Agent Work and Return Record Aid
summary: Supports assignments, delegated returns, handoffs, and concrete decision
  requests.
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
- agentic-development
- authoring-aid
related:
- ../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md
- ../docs/Authoritative/Canon/AgenticDevelopment/delegation-handoff-and-escalation.md
supersedes: []
---

# Agent Work and Return Record Aid

## Purpose

Help write a bounded, usable record without creating an extra approval process.

## Scope

Optional content aid under the selected guide revision. This is not a native ontology template or a required machine schema. If made into a project document, use its applicable ontology class and content template.

## Binding Decisions

### Assignment/intake

- Outcome and acceptance: …
- Accountable owner / executing actor / source of authorization: …
- Scope, owned surfaces, permitted operations, exclusions: …
- Governing inputs, current state, required versus optional capabilities: …
- Dependencies, constraints, decisions needed, and expected return: …
- Delegation allowed? If applicable: bounded recipient, return path, integration owner: …

### Return or handoff

- Completed / partial / blocked scope and changed artifacts/state: …
- Actual verification and evidence, with limits/skips/failures: …
- Findings and response/disposition links: …
- Open assumptions, risks, and decisions still needed: …
- Recipient, requested next action, and responsibility being offered: …
- Intake accepted? By whom, for what scope? Current owner if pending/rejected: …

### Escalation when needed

State the concrete decision, eligible owner, options/impact, preserved partial work, dependent action held, and independent authorized work that can continue. Do not treat the request as approval. A project may bind these concerns to typed YAML/JSON for automation; define/validate that schema explicitly rather than assume this aid supplies one.

## Constraints

Use actual assignments, artifacts, checks, and authority. Omit irrelevant fields or combine them when meaning remains inspectable. Placeholders and example observations are not evidence.

## Non-Goals

No automatic execution, delegation, transmission, approval, or publication authority.

## Related Artifacts

- [Authority](../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md)
- [Transitions](../docs/Authoritative/Canon/AgenticDevelopment/delegation-handoff-and-escalation.md)
