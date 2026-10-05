---
id: HID-TSK-0002
uid: 019c4d3c-55df-770b-a3ca-3a3933e2a2a1
type: Task
title: Test initialization
state: Done
priority: P2
parent: ~
duplicate_of: ~
owner: codex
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
updated: 2026-08-31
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

# Intent Amendments

- timestamp: 2026-08-30T14:43:21Z
  author: codex
  state: Ready
  applies_to: Context, Approach
  reason: Reactivation Review found the 2026-08-09 tautological-test premise stale after the product branch added twelve behavioral regressions.
  correction: Refresh and continue. The existing Plugin.HorizonInteract suite now has twelve non-tautological tests covering HID-BUG-0001, HID-BUG-0002, and HID-BUG-0003. Keep the Goal and Acceptance Criteria: finish the uncovered delay-boundary, invalid-target, lifecycle, and authority matrix. Add only policy-independent coverage until HID-ISS-0001 records the human Shared Progress versus Independent Progress decision; keep defect-specific assertions traceable to their owning HID Bug.
  follow_up: Clarify Ready fields directly when this changes executable scope; otherwise keep as amendment evidence.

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
2026-08-30 22:43 [agent=codex] Intent Amendment appended: Reactivation Review found the 2026-08-09 tautological-test premise stale after the product branch added twelve behavioral regressions. | Clarify Ready fields directly when this changes executable scope; otherwise keep as amendment evidence.
2026-08-30 22:45 [agent=codex] State: Ready -> InProgress: Reactivation Review outcome: refresh and continue. The stale tautological-test premise is corrected by Intent Amendment; the Goal and Acceptance Criteria remain current, KOB intent preflight is no-drift, and the Ready gate passes. Start policy-independent delay-boundary, invalid-target, lifecycle, and authority coverage only; HID-ISS-0001-dependent Shared versus Independent assertions remain out of scope until human confirmation. [Ready gate validated]
2026-08-31 03:25 [agent=sisyphus] [model=openai/gpt-5.6-sol] Implementation and validation evidence (2026-08-31): added only Plugins/HorizonInteract/Source/HorizonInteract/Private/Test/HorizonInteractLifecycle.spec.cpp on branch codex/hid-tsk-0002-test-foundation based at plugin 3b872b6aa0dde0b6de3cdd433458c600d770c641; source sha256=978bab6e964679c0b24d234fbe924a0ef74925cba189c0ca3d6266237c856d1d. Six policy-independent cases cover below-threshold delay/progress/tick payload, boundary crossing and clamp with exactly-once start, pre-start release reset versus preserve, authority-owned local abort cleanup/idempotence, authority-owned finish cleanup/idempotence, and null/expired weak-target safety. The first runtime run exposed an invalid test-only initial tick assumption; the test now establishes the disabled-tick precondition explicitly, no runtime source changed, and an incremental HorizonInteractDemoEditor rebuild succeeded. Authoritative clean-root evidence: suite=full, filter=Plugin.HorizonInteract, discovered=18, executed=18, matched=18, succeeded=18, failed=0, UAT ExitCode=0; required-test-evidence status=passed. OpenCppCoverage is parseable and usable with exact UnrealEditor-HorizonInteract.dll and plugin source anchors, classes=19, lines=1181/1369, line-rate=86.27%; CI contract validation passed. Result index sha256=ce53cbcb492e413a35e806c67772056fbe01dcf5a0caeed4f153881660450390, required evidence sha256=a53ff579f3a61954b5dfebac126098a6efca5538452145207cc49c0653e0b051, Cobertura sha256=82830fa7e4eea40188e03907d50b606fdf93689c92d1671e9e63eea230df57d4. Sequential Win64 Shipping BuildPlugin completed with ExitCode=0 and log sha256=65a1f914040d4a13f567e40028ea7b85377c6b219fd14ca0323857080afc19b4; preserved release ZIP remained byte-identical at e8bb0ace3cb7083957a59767c7d2c3154110bf14d8b97140de951462735f1883. LSP diagnostics, diff whitespace, ASCII, and 120-column checks passed. Oracle read-only review found no blocking correctness issue and confirmed deterministic teardown, callbacks, weak targets, authority path, and manual delay timing. Review note: three assertions intentionally lock current interactor-before-object callback order although the public header does not document it; exact 1.0 threshold, post-destruction selection tick/GC, pawn-owned lookup, and client/RPC prediction remain non-blocking residual coverage. Do Not Compliance: no Shared versus Independent Progress assertion, runtime/API change, external provider, release artifact publication, tag mutation, or parallel UAT was performed. The new test file remains uncommitted; implementation_commit, target reachability, parent gitlink, and remote publication evidence are therefore intentionally absent and this item is not Done.
2026-08-31 03:26 [agent=sisyphus] State: InProgress -> Review: All policy-independent implementation, automation, strict coverage, Shipping, and independent read-only review gates passed. Ready for source commit/review; not Done because the test file is still uncommitted and no target-branch reachability or remote publication evidence exists.
2026-08-31 06:46 [agent=sisyphus] [model=openai/gpt-5.6-sol] Branch convergence: side_branch_delivery=explicit-human-choice; human selection=Publish both dedicated branches. Plugin implementation_commit=ea47eb6c49badeec5567ff413522eb7e77b8897c; target_branch=codex/hid-tsk-0002-test-foundation; reachable_from_target=true; remote_publication=origin/codex/hid-tsk-0002-test-foundation@ea47eb6c49badeec5567ff413522eb7e77b8897c. Parent integration_commit=b1b67673dcfab651d2d166a1a4faa07c1a093174; target_branch=codex/hid-tsk-0002-test-foundation; reachable_from_target=true; remote_publication=origin/codex/hid-tsk-0002-test-foundation@b1b67673dcfab651d2d166a1a4faa07c1a093174; branch_base=04d6a1c38d7c9f1881a8d259734de9830266ab08. nested_gitlink=HorizonInteractDemo@b1b67673dcfab651d2d166a1a4faa07c1a093174 pins Plugins/HorizonInteract@ea47eb6c49badeec5567ff413522eb7e77b8897c and preserves Build/Base@0ca2a1b129bad18067407dcc118807b3ca93337a. Both remote refs were independently resolved after push; no force push, tag, artifact, Build/Base, or unrelated path mutation occurred.
2026-08-31 06:46 [agent=sisyphus] State: Review -> Done: Acceptance is complete and validated: six policy-independent lifecycle cases, 18/18 automation, strict usable coverage, Win64 Shipping, Oracle review, and explicit-human-choice side-branch publication with independently resolvable plugin and parent gitlink commits.
