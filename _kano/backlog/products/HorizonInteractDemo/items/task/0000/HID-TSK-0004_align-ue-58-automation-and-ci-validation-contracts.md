---
id: HID-TSK-0004
uid: 019fe4de-a977-700a-af5e-950783b86a5e
type: Task
title: Align UE 5.8 automation and CI validation contracts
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
updated: 2026-08-12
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
2026-08-12 18:00 [agent=codex] Reactivation preflight: no drift. Fast-forwarded the clean tracked baseline to origin/main and updated Build/Base only to the already-pinned submodule revision; no Build/Base change is in task scope. The five-minute timeout mismatch, contradictory bValidatePlugins=false product setting, missing primary-entrypoint gate forwarding, UE 5.7 documentation, and unsafe checkout/pull guidance all remain. Current shared-library contract still defines bValidatePlugins as the master plugin-validation opt-in. Proceeding with product-owned local contract changes only; no live Jenkins mutation or build trigger.
2026-08-12 18:00 [agent=codex] State: Ready -> InProgress: Implementation started after Ready, intent-stack, work-order admission, current shared-library contract, and no-drift reactivation checks passed. [Ready gate validated]
2026-08-12 18:18 [agent=codex] Validation: python -B Build/Script/contracts/validate_ci_contract.py passed; the same contract passed through the pinned Build/Base Pixi environment; injected disabled and duplicate bValidatePlugins settings were both rejected; the UE 5.8 installed-build Gauntlet automation project compiled with 0 warnings and 0 errors; the shared consumer audit reported 0 FAIL and one pre-existing CFGW002 bootstrap-label recommendation; the configured Jenkins declarative-linter validated .jenkins/Jenkinsfile; git diff --check passed. No full Gauntlet execution or live Jenkins build was run because runtime rollout proof is outside this local-contract task.
2026-08-12 18:18 [agent=codex] Do Not Compliance: Task completion OK; self-contained task intent satisfied. Parent alignment WARN because no parent chain is defined, with no conflicting intent found. Build/Base rollout OK: the checkout was updated only to the product's already-pinned revision and the gitlink is unchanged. Shared Jenkins library OK: no library files changed. Live Jenkins mutation/trigger OK: none performed; only read-only job evidence and declarative syntax validation were queried. Intent amendments OK: none. Known limitation: no full Gauntlet run or live Jenkins build was executed.
2026-08-12 18:18 [agent=codex] State: InProgress -> Review: Implementation and local validation complete; moving to Review with full-runtime and live-build proof explicitly out of scope.
2026-08-12 18:20 [agent=codex] Branch convergence: target=main; implementation_commit=a39bf7f98ff873bb9565dbf836972360d33a5a79; reachable_from_target=true; remote_publication=origin/main; nested_gitlink=HorizonInteractDemo@a39bf7f98ff873bb9565dbf836972360d33a5a79. Independent read-only ls-remote and ancestry checks confirmed local HEAD, origin/main, and remote main at the implementation commit. The dirty/diverged outer D:/_work/_Horizon aggregate gitlink remains intentionally untouched under the independent-product boundary.
2026-08-12 18:21 [agent=codex] State: Review -> Done: Acceptance criteria, local contracts, compile evidence, review, publication, and branch convergence are complete; no live build or Build/Base rollout was part of scope.
