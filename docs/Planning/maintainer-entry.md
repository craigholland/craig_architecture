---
id: craig-architecture-docs-planning-maintainer-entry
title: Maintainer Entry
summary: Keep repository authoring routes outside consumer requirement closure.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- adoption
- candidate
related:
- ../../AGENTS.md
- ../../__ai__.md
- initial-release-buildout.md
- buildout-status.md
- adoption-and-versioning-candidates.md
supersedes: []
---

# Maintainer Entry

## Objective

Route authorized contributors to live repository instructions and buildout evidence.

## Inputs

[Contributor entry](../../AGENTS.md), [root contract](../../__ai__.md), [authoring binding](../Authoritative/Identity/repository-authoring.md), [operation binding](../Authoritative/Identity/repository-operations.md).

## Proposed Work

Read the [approved plan](initial-release-buildout.md), [status](buildout-status.md), selected source-disposition package and relevant child contract. Maintainer source checks use `python tools/docs.py sources`. Ordinary guide users need none of these records.

## Sequencing

Follow the current bounded assignment and actual authority. Consumer routes remain available through the root README and documentation navigation.

## Risks And Unknowns

Source closure, independent review, candidate activation and publication remain distinct gates.

## Exit Criteria

Current maintenance inputs are discoverable without becoming required consumer reading.

## Related Artifacts

- [Plan](initial-release-buildout.md)
- [Status](buildout-status.md)
- [AD candidates](adoption-and-versioning-candidates.md)
