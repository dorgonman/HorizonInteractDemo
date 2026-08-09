---
id: HID-BUG-0002
uid: 019fe4dd-b4be-7003-8fdb-e7c83a8eed60
type: Bug
title: Fix abort reset and candidate removal state invariants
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

UnregisterInteractObjectComponent aborts the current target whenever any candidate unregisters while idle, without checking candidate identity, but does not abort an active target that leaves range. Separately, OnInteractAborted and the public Reset API leave started or pressed flags set, so future interaction can remain gated.

# Goal

Make candidate removal, abort, and reset transitions preserve one coherent interactor/object state and allow valid future interactions.

# Non-Goals / Do Not

Do not change selector scoring, multi-controller concurrency semantics, network authorization policy, trigger initialization, or public Blueprint signatures.

# Approach

Add focused state-transition regressions first, make unregister behavior target-aware with an explicit active-out-of-range policy, clear the appropriate object/interactor flags on abort and reset, and preserve callbacks exactly once.

# Acceptance Criteria

Removing a non-current candidate does not abort or clear the current candidate. Removing the current idle candidate clears only that candidate and emits the expected abort once. Active out-of-range behavior is explicitly selected and tested. Abort and public Reset clear pressed/started gates so a subsequent interaction can begin. Plugin automation and Win64 shipping build pass.

# Risks / Dependencies

Changing active out-of-range handling may affect gameplay that relied on continuing interaction after overlap exit. Callback order and network RPC paths must not double-fire. Multi-controller behavior is explicitly deferred to HID-ISS-0001.

# Worklog

2026-08-09 12:52 [agent=codex] Created item; Duplicate admission: query=OnInteractAborted ResetState bInteractStarted candidate removal state invariants; scope=HorizonInteractDemo and shared backlog exact search; candidates=none; read=none; decision=create; override=false; rationale=No matching implementation item exists; the defect cluster shares one interaction-state acceptance boundary.
2026-08-09 13:29 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:29 [agent=codex] State: Proposed -> Ready: Ready and queued after HID-BUG-0001; active out-of-range policy must be confirmed by tests before implementation.
