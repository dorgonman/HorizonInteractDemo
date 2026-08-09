---
id: HID-TSK-0005
uid: 019fe4de-e0ce-7001-856f-230f60354047
type: Task
title: Review and roll the UE 5.8 Build Base automation delta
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

HorizonInteractDemo pins Build/Base at fc71a816, while the locally cached origin/main is 27 commits ahead and includes UE 5.8 BuildGraph and Gauntlet fixes. The current editor test wrapper resolved HorizonUIPluginDemoTest, fell back to BootTest, and failed before test execution because no matching editor build was selected.

# Goal

Review and adopt the exact shared Build/Base revision needed for HorizonInteractDemo UE 5.8 build and Gauntlet correctness, with a bounded gitlink update and consumer validation.

# Non-Goals / Do Not

Do not blindly advance to cached origin/main. Do not bundle shared packager metadata exclusion unless HUP-BUG-0017 is implemented and reviewed. Do not reset or clean consumer artifacts.

# Approach

Refresh remote state, inspect the fc71a816 to candidate delta, identify the minimal reviewed target containing the project-local Gauntlet loading fixes, run shared contracts in Build/Base, update the product gitlink, and prove one editor automation plus one shipping plugin build.

# Acceptance Criteria

The selected Build/Base commit and included fix set are documented. Shared contracts pass at that commit. HorizonInteractDemo resolves HorizonInteractDemoTest rather than HorizonUIPluginDemoTest or BootTest. Plugin.HorizonInteract automation executes successfully through the repo wrapper, the Win64 shipping plugin build passes, and the parent gitlink points to the validated commit.

# Risks / Dependencies

The cached 27-commit count may be stale until fetch. The delta is shared across products and may include unrelated behavior. UAT must run sequentially, and other workstation UBT jobs can temporarily block the global mutex.

# Worklog

2026-08-09 12:53 [agent=codex] Created item; Duplicate admission: query=Build Base 27 commits UE 5.8 automation delta gitlink; scope=HorizonInteractDemo and shared backlog exact search; candidates=HUP-TSK-0008; read=HUP-TSK-0008; decision=create; override=true; rationale=HUP-TSK-0008 owns shared pipeline metadata; this product task owns reviewing and adopting the exact consumer gitlink with local validation.
2026-08-09 13:31 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:31 [agent=codex] State: Proposed -> Ready: Ready and queued. Current HID-BUG-0001 validation recorded the wrapper misresolution as direct evidence; no gitlink update is included in the active Bug.
2026-08-09 13:34 [agent=codex] Observed consumer evidence during HID-BUG-0001 validation: Build/Script/win64/editor/test.sh resolved configured node HorizonUIPluginDemoTest, found no project-local candidate, used engine BootTest, then failed with ExitCode 152 because the editor build source could not resolve HorizonInteractDemoEditor.target. Direct UBT plus UnrealEditor-Cmd automation succeeded, isolating this as wrapper/Build Base wiring rather than a plugin source failure.
