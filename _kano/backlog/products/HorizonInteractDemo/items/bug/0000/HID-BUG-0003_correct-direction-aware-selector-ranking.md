---
id: HID-BUG-0003
uid: 019fe4dd-fcef-7001-87c4-686ffe684bda
type: Bug
title: Correct direction-aware selector ranking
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

PreferNearestWithSameDirection sorts front-facing candidates by dot(direction, forward) multiplied by distance squared in ascending order. At equal distance, a sideways candidate therefore wins over a directly forward candidate, contradicting the documented same-direction preference.

# Goal

Rank eligible interaction candidates deterministically so forward alignment is preferred while distance remains a stable secondary factor.

# Non-Goals / Do Not

Do not change the contracts of the other selector classes, interaction lifecycle state, candidate registration, or public selector class names.

# Approach

Encode direction and distance cases in automation tests, replace the inverted composite score with an explicit deterministic comparison, and avoid mutating semantics for candidates behind the interactor without test evidence.

# Acceptance Criteria

At equal distance, the most forward-aligned candidate wins. At equal alignment, the nearest candidate wins. Behind and invalid candidates follow an explicitly tested ordering. Tie behavior is deterministic. Plugin automation and Win64 shipping build pass.

# Risks / Dependencies

Existing projects may have unknowingly adapted to the inverted ordering. Floating-point ties need a stable rule. Invalid owner pruning may require a separate hardening change if it expands the patch.

# Worklog

2026-08-09 12:53 [agent=codex] Created item; Duplicate admission: query=PreferNearestWithSameDirection direction-aware selector ranking; scope=HorizonInteractDemo and shared backlog exact search; candidates=none; read=none; decision=create; override=false; rationale=No matching implementation item exists; KOA-TSK-0208 only documents the selector publicly.
2026-08-09 13:29 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:29 [agent=codex] State: Proposed -> Ready: Ready and queued as a focused selector regression after state lifecycle coverage.
2026-08-09 15:52 [agent=codex] Reactivation review: no drift. release_5.8.0 source at 55c78e95cec693c8d45d59f10ad7581c6fd130e9 retains the ranking introduced by 7d9388e7265238c498e4f76792d350728f50fe19 and mechanically simplified by 1743ed43de8f4481f4475329db2f06c7a542107f; no selector tests or newer policy supersede the ticket. The affected PreferNearestWithSameDirection class is opt-in because e1ed491f4994ac7fd10261fdfa597803c74d1c55 made PreferNearest the default.
2026-08-09 15:52 [agent=codex] Intent Preflight: active=HID-BUG-0003; stack=standalone product Bug; local goal=deterministic direction-aware ranking; Do Not=other selector contracts, lifecycle, registration, public selector names, default selector, and candidate pruning; policy=valid owner-backed candidates first, alignment descending, distance squared ascending, exact ties preserve registration order, zero offset has neutral alignment, invalid entries remain stable last and all-invalid returns null; behind candidates use the same lexicographic policy; approach=world-backed selector regressions then one override-only implementation; stop conditions=public API change, default selector change, comparator strict-ordering risk, or required lifecycle mutation.
2026-08-09 15:52 [agent=codex] State: Ready -> InProgress: No-drift preflight passed; starting selector-only regressions and stable lexicographic ranking. [Ready gate validated]
2026-08-09 16:12 [agent=codex] Implementation and validation: replaced composite dot-times-distance scoring with stable lexicographic ranking (rankable first, alignment descending, distance squared ascending), exact ties preserve registration order, zero offset is neutral, and invalid candidates remain stable last without pruning. Removed the nearest-only selector's redundant parent call so its nearest-front contract does not inherit the corrected parent ordering. UE 5.8 HorizonInteractDemoEditor Win64 Development succeeded. Intermediate/BuildArtifacts/HID-BUG-0003/AutomationReport/index.json reports 12 succeeded, 0 failed, 0 warnings, 0 not run, including five selector regressions. Build/Script/win64/plugin/shipping.sh succeeded with AutomationTool ExitCode=0, BUILD SUCCESSFUL, and All plugins built successfully. Packaged descriptor is VersionName=5.8.0, EngineVersion=5.8.0, Installed=true with 82 files; source Installed=false remains the release policy.
2026-08-09 16:12 [agent=codex] Do Not Compliance - Task completion: OK - direction-first selection, distance secondary ordering, stable ties, behind policy, zero-offset policy, and invalid/all-invalid handling are implemented and covered. Parent alignment: OK - standalone HorizonInteractDemo Bug with no parent conflict. Non-Goals checked: OK - default selector class, public selector names/signatures, candidate registration/lifecycle, candidate membership, PreferNearest, UnderCursor, 3D forward semantics, and network behavior are unchanged. Intent amendments resolved: OK - no drift; nearest-only same-direction was isolated by removing only its redundant parent call and its distinct-distance nearest-front contract is covered. Validation evidence: UE 5.8 Editor build, 12/12 focused automation, and Win64 Shipping BuildPlugin. Limitations and follow-ups: PreferNearestOnlySameDirection retains its legacy invalid-owner dereference risk and unspecified equal-distance tie behavior; custom subclasses that intentionally call this parent inherit the corrected ranking; tolerance-based near-ties are intentionally not introduced because they would violate strict comparator ordering.
2026-08-09 16:12 [agent=codex] State: InProgress -> Review: Implementation and required validation complete; moving to Review before repository convergence.
2026-08-09 16:15 [agent=codex] Branch convergence: target=release_5.8.0; implementation_commit=498c59c3a4285f3ef3bdfcb2d556e00a4b4a012d; reachable_from_target=true; remote_publication=origin/release_5.8.0.
2026-08-09 16:18 [agent=codex] Nested repository convergence: product_commit=07337ebc885d1192492f7e56e10ec390724a236a; product_target=main; reachable_from_target=true; remote_publication=origin/main; recorded gitlink=498c59c3a4285f3ef3bdfcb2d556e00a4b4a012d. The outer D:/_work/_Horizon aggregate gitlink remains intentionally untouched because that root contains unrelated dirty/diverged product state.
2026-08-09 16:18 [agent=codex] State: Review -> Done: Review evidence and nested repository convergence verified; all acceptance criteria are satisfied.
2026-08-09 16:18 [agent=codex] Branch convergence: target=main; implementation_commit=07337ebc885d1192492f7e56e10ec390724a236a; reachable_from_target=true; remote_publication=origin/main; nested_gitlink=HorizonInteractDemo@07337ebc885d1192492f7e56e10ec390724a236a:Plugins/HorizonInteract@498c59c3a4285f3ef3bdfcb2d556e00a4b4a012d; child_target=release_5.8.0; child_remote_publication=origin/release_5.8.0.
