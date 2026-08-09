---
id: HID-TSK-0006
uid: 019fe4e3-426f-7009-a303-0753967c1f83
type: Task
title: Remove product tool metadata and rebuild the marketplace artifact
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

The current untracked build-44 marketplace candidate contains two tracked HorizonInteract/.kano entries. HUP-BUG-0017 owns the shared packager exclusion and archive guard; HorizonInteractDemo still owns removing product tool metadata, adopting the shared fix, rebuilding, and proving the consumer artifact.

# Goal

Produce a clean, reproducible HorizonInteract build-44 marketplace artifact with no internal tool metadata and complete manifest/hash evidence.

# Non-Goals / Do Not

Do not implement the shared packager root fix here. Do not reuse or silently overwrite the current invalid untracked zip. Do not publish the rebuilt artifact or modify release tags in this task.

# Approach

After HUP-BUG-0017 is delivered, remove tracked plugin .kano metadata through a scoped plugin commit and ignore rule, roll the validated Build/Base/plugin gitlinks, rebuild with the canonical packager, inspect every archive path, and retain manifest and SHA-256 evidence.

# Acceptance Criteria

The source plugin has no tracked .kano payload and ignores tool metadata. The rebuilt archive has zero .kano path components, Installed=true, Version 44, and VersionName 5.8.0. Manifest includedFiles and SHA-256 match the archive. Parent gitlinks identify the exact validated plugin and Build/Base commits. The pre-existing invalid zip remains preserved or is retired only with explicit authorization.

# Risks / Dependencies

This task is blocked by HUP-BUG-0017. Plugin metadata removal must not delete user-local caches or credentials. The current artifact is untracked and may be used by another workflow, so no cleanup is implied.

# Worklog

2026-08-09 12:58 [agent=codex] Created item; Duplicate admission: query=HorizonInteract .kano metadata marketplace artifact rebuild; scope=HorizonInteractDemo and horizon-unreal-pipeline; candidates=HUP-BUG-0017; read=HUP-BUG-0017; decision=create; override=true; rationale=HUP-BUG-0017 owns the shared packager fix; this distinct product task owns plugin metadata cleanup, gitlink rollout, and consumer artifact proof.
2026-08-09 13:31 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:32 [agent=codex] State: Proposed -> Ready: Ready but blocked on shared HUP-BUG-0017; no artifact cleanup or publication is authorized.
