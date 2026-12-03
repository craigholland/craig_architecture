---
id: craig-architecture-docs-authoritative-canon-ci-readme
title: CI and Repeatable Verification Routes
summary: Routes selected checks, trustworthy execution, evidence packets and hosted-provider
  observations.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- ci
- core-guidance
related:
- ../Verification/README.md
- check-selection-and-execution.md
- ../../../../examples/verification-packet.md
supersedes: []
---

# CI and Repeatable Verification Routes

## Purpose

Routes selected checks, trustworthy execution, evidence packets and hosted-provider observations.

## Scope

Use this route to select checks and explain what actually ran, or to assess a pipeline's evidence before relying on it. Hosted jobs and automated packets apply only under the project's selected verification and operation policies.

## Binding Decisions

Start with [check selection/execution](check-selection-and-execution.md), then [packet/finalization](packets-and-finalization.md) if durable automated evidence is useful. [Automation trust](automation-and-trust.md) covers executable commands, affected selection and writeback. [Verification routes](../Verification/README.md) govern meaningful proof and review.

A project may run checks locally, in a dedicated worker, in hosted CI, or in a combination. Bind which results satisfy which gate and which provider observations are supplementary telemetry. Local execution does not inherently outrank hosted execution; hosted status does not inherently establish the intended checks ran. A job absent because billing, selection or capacity prevented execution is not an executed application-test pass or fail.

Use core minimum evidence for simple work. A manifest-driven profile, machine evidence, transcripts, digest/finalization and hosted enforcement are additional choices. The [worked example](../../../../examples/verification-packet.md) supplies local example schemas and a read-only checker; it is not a universal profile or a real CI run.

## Constraints

Verify the actual command, selected inputs, checked revision and effect scope. A job or packet cannot authorize credentials, writeback or publication; follow the [operation owner](../RepoManagement/operation-authority.md) before enabling those effects.

## Non-Goals

No compulsory CI provider, machine evidence format or automatic publication from a green job.

## Related Artifacts

- [Verification](../Verification/README.md)
- [Check execution](check-selection-and-execution.md)
- [Packet example](../../../../examples/verification-packet.md)
