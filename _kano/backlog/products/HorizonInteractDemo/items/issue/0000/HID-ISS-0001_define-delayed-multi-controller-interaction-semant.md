---
id: HID-ISS-0001
uid: 019fe4de-1c79-700e-bb98-4fafbd6b68f3
type: Issue
title: Define delayed multi-controller interaction semantics
state: Ready
priority: P2
parent: ~
duplicate_of: ~
owner: ~
area: general
iteration: backlog
work_intent: implementation
execution_mode: ~
result_contract: ~
evidence_requirement: ~
follow_up_policy: ~
no_go_or_defer_policy: ~
intent.author: ~
intent.source: ~
intent.owner: ~
intent.rationale: ~
intent.reviewers:
  []
intent.provenance_refs:
  []
intent.conflicts_with:
  []
intent.supersedes:
  []
created: 2026-08-09
updated: 2026-08-09
external:
  {}
links:
  relates:
    []
  blocks:
    []
  blocked_by:
    []
decisions:
  []
tags:
  []
---

# Context

bCanInteractWithMultipleController is editor-visible for delayed interaction, but the implementation consults it only on the no-delay path. Delayed interaction shares one pressed flag and one timer, so one controller release stops all controllers and completion starts every stored controller together. The intended concurrency contract is not documented.

# Goal

Select and document the authoritative delayed multi-controller interaction semantics, produce a reproducible test matrix, and split an implementation Bug or Task only after the contract is explicit.

# Non-Goals / Do Not

Do not implement per-controller state in this Issue. Do not change network RPC reliability, local prediction, selector behavior, or single-controller semantics.

# Approach

Enumerate press/release/start/abort sequences for two controllers, compare plausible shared-progress and independent-progress models against current property metadata and callbacks, record the chosen human-facing contract, and define implementation/test follow-ups.

# Acceptance Criteria

The Issue records the chosen shared-versus-independent progress model, release and abort behavior, callback cardinality/order, late-join behavior, authority ownership, and a two-controller test matrix. A focused executable follow-up is created or the current behavior is explicitly accepted with documentation changes.

# Risks / Dependencies

Changing concurrency semantics can affect networked gameplay and serialized Blueprint expectations. Current code does not provide enough evidence to choose policy automatically; human confirmation may be required before the follow-up enters InProgress.

# Worklog

2026-08-09 12:53 [agent=codex] Created item; Duplicate admission: query=multi-controller multiple controller delayed interaction shared timer release semantics; scope=HorizonInteractDemo and shared backlog exact search; candidates=none; read=none; decision=create; override=false; rationale=No matching item exists and the intended concurrency contract requires pre-triage before implementation.
2026-08-09 13:29 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:29 [agent=codex] State: Proposed -> Ready: Ready for bounded contract investigation; implementation remains blocked on explicit concurrency semantics.
