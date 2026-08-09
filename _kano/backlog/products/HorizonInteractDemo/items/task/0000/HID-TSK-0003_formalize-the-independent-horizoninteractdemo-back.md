---
id: HID-TSK-0003
uid: 019fe4dc-21fc-700e-b740-a953cd5d5ee5
type: Task
title: Formalize the independent HorizonInteractDemo backlog product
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

The user confirmed on 2026-08-09 that HorizonInteractDemo is an independent repo-local product. Its legacy HR prefix collides with several Horizon products and a different shared-backlog product, while the local backlog contains one UID-bearing placeholder item.

# Goal

Establish HorizonInteractDemo as the canonical independent repo-local product with the unique HID prefix while preserving existing UID history and keeping derived backlog cache out of Git.

# Non-Goals / Do Not

Do not migrate or edit any other Horizon product. Do not relocate this backlog into the shared root. Do not alter HorizonInteract runtime source or release artifacts in this task.

# Approach

Use the supported KOB prefix migration after a reviewed dry-run, preserve the existing item UID, retain the migration receipt, add the missing repo-local backlog cache ignore rule, synchronize sequences, validate config and UIDs, and refresh dashboards.

# Acceptance Criteria

The project config registers HorizonInteractDemo with prefix HID. The existing item keeps UID 019c4d3c-55df-770b-a3ca-3a3933e2a2a1 and uses an HID display ID. No repo-local HR item IDs or references remain. /_kano/backlog/.cache/ is ignored. KOB config validation, UID validation, sequence sync, exact ID search, and view refresh succeed. The migration receipt is retained.

# Risks / Dependencies

KOB 0.0.5 prefix apply is not fully atomic and its rollback hint is unsafe; inspect exact diffs and stop on partial migration. Preserve all unrelated untracked release and CI-script directories and concurrent workspace worktrees.

# Worklog

2026-08-09 12:50 [agent=codex] Created item; Duplicate admission: query=independent HorizonInteractDemo backlog product identity prefix migration; scope=HorizonInteractDemo; candidates=none; read=none; decision=create; override=false; rationale=No matching repo-local item exists; this records the human decision and the product identity migration.
2026-08-09 12:51 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 12:51 [agent=codex] State: Proposed -> InProgress: Implementation started after the human confirmed independent product ownership. The reviewed KOB migration changed HR to HID and preserved the placeholder UID; remaining scope is cache-ignore hygiene and full validation. [Ready gate validated]
2026-08-09 14:09 [agent=codex] Implementation complete: migrated HorizonInteractDemo from the colliding HR prefix to unused HID, preserved the existing item UID, recorded the migration receipt, synchronized sequences, validated config and UUIDs, refreshed dashboards, and ignored the derived repo-local backlog cache. Exact search found no remaining legacy HR item references. Moving to Review pending commit and remote convergence evidence.
2026-08-09 14:09 [agent=codex] State: InProgress -> Review: Independent product authority, HID prefix migration, validation, and backlog inventory are complete; awaiting commit and remote convergence evidence.
2026-08-09 14:10 [agent=codex] Do Not Compliance Report: PASS. No other Horizon product was migrated or edited, the backlog remains repo-local, and this task did not alter runtime source or release artifacts. Pre-existing zip and CI-script directories were preserved.
2026-08-09 14:15 [agent=codex] Branch convergence: target=main; implementation_commit=8d5b807c17894ef07dfdf044c914291879f0b326; reachable_from_target=true through 70e265e102c6ff68e7d7a54315e45413f80570e0; remote_publication=origin/main verified. All acceptance criteria are satisfied.
2026-08-09 14:15 [agent=codex] State: Review -> Done: Independent HID product authority, prefix migration, inventory, validation, receipt, and cache hygiene are complete and published.
