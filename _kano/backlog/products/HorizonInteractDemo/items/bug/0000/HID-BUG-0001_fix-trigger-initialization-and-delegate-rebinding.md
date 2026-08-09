---
id: HID-BUG-0001
uid: 019fe4dd-6bb0-700b-a05d-7d73aa7da9da
type: Bug
title: Fix trigger initialization and delegate rebinding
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

UHorizonInteractObjectComponent::Init assigns TriggerComponentWeakPtr and then calls ClearTrigger, which immediately resets the new pointer before delegates are added. The initialized component therefore reports no trigger, and repeated or null initialization cannot detach the previous trigger delegates. Git blame traces the behavior to 7d9388e7265238c498e4f76792d350728f50fe19 from 2021-01-03.

# Goal

Make initialization retain exactly one current trigger and safely replace or clear its overlap delegate bindings.

# Non-Goals / Do Not

Do not change widget lifecycle, abort/reset behavior, controller semantics, reflected properties, Blueprint signatures, or other public API. Do not add EndPlay cleanup, RemoveAll, or unrelated delegate changes.

# Approach

Call ClearTrigger before storing the replacement trigger, leave ClearTrigger behavior unchanged, and replace the tautological automation assertion with a transient-object regression covering initial bind, replacement unbind/rebind, and null clear.

# Acceptance Criteria

After Init(triggerA), GetTriggerComponent returns triggerA and both overlap delegates are bound. After Init(triggerB), triggerA no longer has this component handlers, triggerB is retained and bound, and unrelated delegate behavior is not removed. After Init(nullptr), triggerB handlers are removed and GetTriggerComponent returns null. Plugin.HorizonInteract automation and the Win64 shipping plugin build pass. Only the object component implementation and its focused spec change in the plugin repo.

# Risks / Dependencies

Dynamic multicast delegate inspection must distinguish this component handlers from unrelated bindings. Automation objects need safe lifetime management. Repeated Init users will stop accumulating old active triggers, which is the intended singular-trigger contract.

# Worklog

2026-08-09 12:52 [agent=codex] Created item; Duplicate admission: query=ClearTrigger TriggerComponentWeakPtr trigger initialization delegate rebinding; scope=HorizonInteractDemo and shared backlog exact search; candidates=none; read=none; decision=create; override=false; rationale=No matching implementation item exists; KOA-TSK-0208 is public-surface audit only.
2026-08-09 13:00 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:00 [agent=codex] State: Proposed -> InProgress: Intent Preflight: active=HID-BUG-0001; stack=standalone product Bug; inherited intent=independent HorizonInteractDemo product reliability; local goal=retain and replace exactly one trigger binding; Do Not=no widget, state-machine, EndPlay, public-API, or release changes; approach=move ClearTrigger before assignment and add one transient-object regression; stop conditions=unexpected public ABI change, unrelated dirty overlap, or inability to prove delegate replacement. [Ready gate validated]
2026-08-09 13:34 [agent=codex] Validation in progress: direct UBT HorizonInteractDemoEditor Win64 Development succeeded and compiled/linked HorizonInteract. Headless UnrealEditor-Cmd ran Plugin.HorizonInteract with report Intermediate/BuildArtifacts/HID-BUG-0001/AutomationReport/index.json: succeeded=1, failed=0, test=Tracks, replaces, and clears its trigger binding. The repo Gauntlet wrapper did not execute product tests because current Build/Base resolved HorizonUIPluginDemoTest, fell back to BootTest, and exited 152 before launch; tracked by HID-TSK-0005. First Shipping BuildPlugin attempt did not enter compilation because unrelated Horizon builds held the global UBT mutex; one bounded retry remains pending.
2026-08-09 14:09 [agent=codex] Validation complete: the canonical Build/Script/win64/plugin/shipping.sh retry exited 0. UAT built UnrealEditor Win64 Development, UnrealGame Win64 Development, and UnrealGame Win64 Shipping, reported BUILD SUCCESSFUL, and packaged Intermediate/BuildPlugin/HorizonInteract/HorizonInteract.uplugin with Win64 binaries. The focused Plugin.HorizonInteract automation report remains 1 succeeded, 0 failed, 0 warnings, and 0 not run. git diff --check passes and plugin scope remains the two accepted source files.
2026-08-09 14:09 [agent=codex] State: InProgress -> Review: Implementation and required editor, focused automation, and Win64 Shipping package validations pass; awaiting commit and remote convergence evidence.
2026-08-09 14:10 [agent=codex] Do Not Compliance Report: PASS. Widget lifecycle, abort/reset behavior, controller semantics, reflected properties, Blueprint signatures, public API, EndPlay cleanup, RemoveAll behavior, and release content were not changed. The plugin diff is limited to the accepted object component implementation and focused automation spec.
2026-08-09 14:11 [agent=codex] Branch convergence: target=release_5.8.0; implementation_commit=18c538b7fae651de1590743a20e51b6b13e31214; reachable_from_target=true; remote_publication=origin/release_5.8.0 at the same SHA. HorizonInteractDemo main gitlink convergence remains pending.
2026-08-09 14:15 [agent=codex] Parent convergence: HorizonInteractDemo target=main; parent_commit=70e265e102c6ff68e7d7a54315e45413f80570e0 pins HorizonInteract implementation_commit=18c538b7fae651de1590743a20e51b6b13e31214; reachable_from_target=true; remote_publication=origin/main and origin/release_5.8.0 verified at those SHAs. All acceptance criteria are satisfied.
2026-08-09 14:15 [agent=codex] State: Review -> Done: Trigger retention and delegate replacement are fixed; focused automation and canonical Win64 Shipping packaging pass; nested and parent commits are published and converged.
2026-08-09 14:15 [agent=codex] nested_gitlink=HorizonInteractDemo@70e265e102c6ff68e7d7a54315e45413f80570e0:Plugins/HorizonInteract->18c538b7fae651de1590743a20e51b6b13e31214; parent branch origin/main and nested branch origin/release_5.8.0 both verified.
