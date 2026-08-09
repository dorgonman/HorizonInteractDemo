---
id: HID-TSK-0004
uid: 019fe4de-a977-700a-af5e-950783b86a5e
type: Task
title: Align UE 5.8 automation and CI validation contracts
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

The Gauntlet test configuration sets MaxDuration to 5 * 600 seconds while its comment says five minutes. Jenkins config says plugin validation is explicitly enabled but sets bValidatePlugins false, and the primary Jenkinsfile exposes build targets without exposing or forwarding that validation gate. AGENTS and build-path guidance also lag UE 5.8.

# Goal

Align local automation, primary Jenkins plugin validation, and operator documentation with one truthful UE 5.8 validation contract.

# Non-Goals / Do Not

Do not roll Build/Base in this task. Do not modify shared Jenkins library behavior. Do not trigger or reconfigure live Jenkins jobs until local contracts pass and a reviewed rollout is authorized.

# Approach

Correct the intended timeout, expose and forward the primary validation control or intentionally enable it in product config, add a static consumer-config contract, and update UE version and safe build-command documentation.

# Acceptance Criteria

The configured timeout equals the documented duration. The primary Jenkins entrypoint can enable plugin validation and forwards it consistently to the shared library. A static contract fails on contradictory validation settings. AGENTS and build paths match UE 5.8 and do not recommend destructive checkout/pull behavior. Local syntax and contract tests pass.

# Risks / Dependencies

Jenkins shared-library parameter names may have changed and require current contract inspection. Live Jenkins proof is outside local validation and must be recorded separately. Documentation changes must preserve branch-specific release guidance.

# Worklog

2026-08-09 12:53 [agent=codex] Created item; Duplicate admission: query=MaxDuration bValidatePlugins UE 5.8 automation CI validation contracts; scope=HorizonInteractDemo and shared backlog exact search; candidates=none; read=none; decision=create; override=false; rationale=No product-owned implementation item exists; the stale public-surface audit does not cover CI wiring.
2026-08-09 13:30 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:30 [agent=codex] State: Proposed -> Ready: Ready and queued; local contract validation precedes any live Jenkins action.
