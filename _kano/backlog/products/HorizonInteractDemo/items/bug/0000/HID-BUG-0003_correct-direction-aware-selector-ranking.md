---
id: HID-BUG-0003
uid: 019fe4dd-fcef-7001-87c4-686ffe684bda
type: Bug
title: Correct direction-aware selector ranking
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
