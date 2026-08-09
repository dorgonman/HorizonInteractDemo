---
id: HID-BUG-0002
uid: 019fe4dd-b4be-7003-8fdb-e7c83a8eed60
type: Bug
title: Fix abort reset and candidate removal state invariants
state: Done
priority: P2
parent: ~
duplicate_of: ~
owner: codex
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
2026-08-09 14:57 [agent=codex] Reactivation review: no drift. Current release_5.8.0 source at 18c538b7fae651de1590743a20e51b6b13e31214 still matches the ticket evidence; HID-BUG-0001 changed only trigger Init and its spec, and HID-ISS-0001 continues to defer multi-controller semantics. Bug origin: suspect=7d9388e7265238c498e4f76792d350728f50fe19 (reason: blame of Reset, UnregisterInteractObjectComponent, object OnInteractAborted, and ResetState); later commits 40c985ccccb26998117f2bb0079e9123065b08f1 and 1743ed43de8f4481f4475329db2f06c7a542107f fixed callback routing and interactor AbortInteract flags but left these gaps.
2026-08-09 14:57 [agent=codex] Intent Preflight: active=HID-BUG-0002; stack=standalone product Bug; inherited intent=independent HorizonInteractDemo runtime reliability; local goal=preserve one coherent current target and clear single-controller abort/reset gates; Do Not=no selector scoring, multi-controller semantics, network authorization/RPC, trigger initialization, or Blueprint signature changes; policy=current candidate leaving overlap aborts once whether idle or active, non-current removal never aborts current; approach=focused regressions first, identity-guard unregister, caller-specific object abort flag clear, interactor Reset flag clear; stop conditions=public API change, callback duplication/order drift, multi-controller behavior choice, or inability to prove subsequent interaction.
2026-08-09 14:57 [agent=codex] State: Ready -> InProgress: No-drift preflight passed. Starting focused single-controller state-transition regressions and the minimal target-aware unregister/abort/reset fix. [Ready gate validated]
2026-08-09 15:27 [agent=codex] Implementation decision: current-target overlap exit aborts for both idle and active states; non-current removal never aborts. Private abort/unregister reentrancy guards preserve the historical callback-visible current candidate and abort-before-unregister order while preventing duplicate callbacks. Public Reset remains callback-silent and clears interactor gates. Object started state clears when the departing controller is the last active controller, preserving deferred multi-controller behavior.
2026-08-09 15:27 [agent=codex] Validation: UE 5.8 HorizonInteractDemoEditor Win64 Development build succeeded after correcting the TGuardValue weak-pointer type. Focused automation report Intermediate/BuildArtifacts/HID-BUG-0002/AutomationReport/index.json: 7 succeeded, 0 failed, 0 warnings, 0 not run; includes active/idle current removal, non-current removal, object abort restart, pressed-only and started-only Reset gates, and reentrant exactly-once coverage.
2026-08-09 15:38 [agent=codex] Review refinement: replaced the single-slot unregister guard with an in-progress TSet<FObjectKey> so alternating A-to-B-to-A reentry and pending-kill weak-pointer identity cannot duplicate unregister callbacks. The regression now exercises alternating reentry while preserving legacy callback-visible current/candidate state. Object abort coverage exercises last-controller clearing with multi-controller mode enabled.
2026-08-09 15:38 [agent=codex] Final focused validation after the reentrancy refinement: UE 5.8 HorizonInteractDemoEditor Win64 Development succeeded; Intermediate/BuildArtifacts/HID-BUG-0002/AutomationReport_Final/index.json reports 7 succeeded, 0 failed, 0 warnings, 0 not run. Shipping remains pending until the unrelated external AutomationTool job releases the shared validation lane.
2026-08-09 15:44 [agent=codex] Validation complete: Build/Script/win64/plugin/shipping.sh succeeded with AutomationTool ExitCode=0, BUILD SUCCESSFUL, and All plugins built successfully. Packaged descriptor Intermediate/BuildPlugin/HorizonInteract/HorizonInteract.uplugin has VersionName=5.8.0, EngineVersion=5.8.0, Installed=true; 82 packaged files were produced. Source descriptor remains Installed=false by release policy.
2026-08-09 15:44 [agent=codex] Do Not Compliance - Task completion: OK - all acceptance transitions and subsequent-start behavior are covered. Parent alignment: OK - standalone product Bug with no parent conflict. Non-Goals checked: OK - selector scoring, multi-controller concurrency policy, network authorization/RPC, trigger initialization, and public Blueprint signatures are unchanged. Intent amendments resolved: OK - no drift; legacy callback order/current visibility and silent Reset behavior are preserved. Validation evidence: UE 5.8 editor build, 7/7 focused automation, Win64 BuildPlugin Shipping. Limitations and follow-ups: controller-mediated interactor abort delegates and RPC were not exercised by the transient suite; stale invalid multi-controller weak entries and broader concurrency semantics remain deferred to HID-ISS-0001.
2026-08-09 15:44 [agent=codex] State: InProgress -> Review: Implementation and required validation complete; moving to Review before repository convergence.
2026-08-09 15:45 [agent=codex] Branch convergence: target=release_5.8.0; implementation_commit=55c78e95cec693c8d45d59f10ad7581c6fd130e9; reachable_from_target=true; remote_publication=origin/release_5.8.0.
2026-08-09 15:47 [agent=codex] Nested convergence: target=main; parent_commit=6f357b44c93a8b8844821e06a97e118e98eabef2; nested_gitlink=Plugins/HorizonInteract@55c78e95cec693c8d45d59f10ad7581c6fd130e9; reachable_from_target=true; remote_publication=origin/main.
2026-08-09 15:47 [agent=codex] State: Review -> Done: Acceptance criteria, Do Not compliance, validation, plugin publication, and parent gitlink convergence are complete.
