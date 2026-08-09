---
id: HID-TSK-0002
uid: 019c4d3c-55df-770b-a3ca-3a3933e2a2a1
type: Task
title: Test initialization
state: Ready
priority: P2
parent: ~
duplicate_of: ~
owner: ~
area: general
iteration: backlog
work_intent: ~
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
created: 2026-02-11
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

The only HorizonInteract C++ automation spec currently asserts true equals true, so the public interaction state machine has no behavioral regression coverage. This stale Proposed placeholder was reactivated after the 2026-08-09 source audit and the human decision to continue as an independent product.

# Goal

Establish maintainable HorizonInteract automation coverage for core trigger, selection, lifecycle, delay, controller, and authority contracts.

# Non-Goals / Do Not

Do not fix every discovered runtime defect inside this test-foundation task. Do not add external test services or provider dependencies. Do not publish a release artifact.

# Approach

Replace the tautological spec with focused transient-object tests where possible, add world-backed tests only when required, keep defect-specific regression assertions with their owning Bug, and run the plugin automation group plus shipping build as the validation baseline.

# Acceptance Criteria

The tautological assertion is removed. Tests cover trigger initialization/reinitialization, selection changes, press/start/finish/abort/reset transitions, delay boundaries, invalid targets, and the documented controller/authority contract. Plugin.HorizonInteract automation passes and the Win64 shipping plugin build succeeds. Each defect-specific test remains traceable to its owning HID Bug.

# Risks / Dependencies

Some overlap, RPC, or world-lifecycle behaviors may require a transient test world and careful teardown. AutomationTool must run sequentially. Binary Blueprint demo behavior remains outside C++ unit coverage unless explicitly added later.

# Worklog

2026-02-11 23:05 [agent=kiro] Created item
2026-08-09 12:59 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 12:59 [agent=codex] State: Proposed -> Ready: Reactivation Review outcome: refresh and continue. The human confirmed independent product ownership and authorized work; the empty placeholder now defines the product-wide regression-test foundation, while HID-BUG-0001 owns the first trigger regression.
