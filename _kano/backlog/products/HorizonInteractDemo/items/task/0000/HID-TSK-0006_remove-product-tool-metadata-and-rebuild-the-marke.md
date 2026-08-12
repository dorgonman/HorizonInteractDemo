---
id: HID-TSK-0006
uid: 019fe4e3-426f-7009-a303-0753967c1f83
type: Task
title: Remove product tool metadata and rebuild the marketplace artifact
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

The current untracked build-44 marketplace candidate contains two tracked HorizonInteract/.kano entries. HUP-BUG-0019 owns the shared packager exclusion and archive guard; HorizonInteractDemo still owns removing product tool metadata, adopting the shared fix, rebuilding, and proving the consumer artifact.

# Goal

Produce a clean, reproducible HorizonInteract build-44 marketplace artifact with no internal tool metadata and complete manifest/hash evidence.

# Non-Goals / Do Not

Do not implement the shared packager root fix here. Do not reuse or silently overwrite the current invalid untracked zip. Do not publish the rebuilt artifact or modify release tags in this task.

# Intent Amendments

- timestamp: 2026-08-12T11:10:45Z
  author: codex
  state: Ready
  applies_to: Context, Approach, Risks / Dependencies
  reason: Canonical shared backlog origin/main preserves HUP-BUG-0017 as the NuGet credential-transport security bug and allocated HUP-BUG-0019 to the marketplace .kano exclusion during divergence convergence.
  correction: Replace the stale shared dependency identity HUP-BUG-0017 with canonical HUP-BUG-0019. The shared packager-fix scope and the HorizonInteract consumer responsibilities are unchanged.
  follow_up: Clarify Ready fields directly when this changes executable scope; otherwise keep as amendment evidence.

# Approach

After HUP-BUG-0019 is delivered, remove tracked plugin .kano metadata through a scoped plugin commit and ignore rule, roll the validated Build/Base/plugin gitlinks, rebuild with the canonical packager, inspect every archive path, and retain manifest and SHA-256 evidence.

# Acceptance Criteria

The source plugin has no tracked .kano payload and ignores tool metadata. The rebuilt archive has zero .kano path components, Installed=true, Version 44, and VersionName 5.8.0. Manifest includedFiles and SHA-256 match the archive. Parent gitlinks identify the exact validated plugin and Build/Base commits. The pre-existing invalid zip remains preserved or is retired only with explicit authorization.

# Risks / Dependencies

HUP-BUG-0019 is delivered at Build/Base 0ca2a1b. The pre-existing invalid artifact remains untracked and preserved. The rebuilt artifact is local ignored evidence only; no publication, release tagging, full Unreal build, or live Jenkins run is implied.

# Worklog

2026-08-09 12:58 [agent=codex] Created item; Duplicate admission: query=HorizonInteract .kano metadata marketplace artifact rebuild; scope=HorizonInteractDemo and horizon-unreal-pipeline; candidates=HUP-BUG-0017; read=HUP-BUG-0017; decision=create; override=true; rationale=HUP-BUG-0017 owns the shared packager fix; this distinct product task owns plugin metadata cleanup, gitlink rollout, and consumer artifact proof.
2026-08-09 13:31 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:32 [agent=codex] State: Proposed -> Ready: Ready but blocked on shared HUP-BUG-0017; no artifact cleanup or publication is authorized.
2026-08-12 19:10 [agent=codex] Intent Amendment appended: Canonical shared backlog origin/main preserves HUP-BUG-0017 as the NuGet credential-transport security bug and allocated HUP-BUG-0019 to the marketplace .kano exclusion during divergence convergence. | Clarify Ready fields directly when this changes executable scope; otherwise keep as amendment evidence.
2026-08-12 19:10 [agent=codex] Updated Ready fields: Context, Approach, Risks / Dependencies
2026-08-12 19:33 [agent=codex] Dependency delivered: canonical HUP-BUG-0019 is Done; Build/Base implementation 0ca2a1b129bad18067407dcc118807b3ca93337a is reachable from origin/main, and canonical backlog closure 0f1f32d806c728940c0d8d45759211c2f8051273 is reachable from its origin/main. Work-order admission is admitted and the Ready gate remains valid.
2026-08-12 19:33 [agent=codex] State: Ready -> InProgress: Starting the scoped consumer metadata removal, gitlink rollout, and non-overwriting artifact rebuild after HUP-BUG-0019 delivery. [Ready gate validated]
2026-08-12 19:41 [agent=codex] Artifact attached: [hid-tsk-0006-marketplace-plugin-package.json](../../../artifacts/HID-TSK-0006/hid-tsk-0006-marketplace-plugin-package.json) - Attached the canonical non-publishing package manifest for Build/Base 0ca2a1b and plugin 3b872b6. The local ignored artifact hash is f98e3da3b13c9087a20ea8d5921b90858179613bc11c1b4f4ea934c120b9a93d; the preserved legacy candidate remains e8bb0ace3cb7083957a59767c7d2c3154110bf14d8b97140de951462735f1883.
2026-08-12 19:41 [agent=codex] Updated Ready fields: Risks / Dependencies
2026-08-12 19:42 [agent=codex] Implementation validation: plugin commit 3b872b6aa0dde0b6de3cdd433458c600d770c641 removes the two tracked .kano files and adds root /.kano/ ignore; independent diff review reported no actionable findings; source descriptor remains Installed=false, Version=44, VersionName=5.8.0, EngineVersion=5.8.0. Product Build/Base now points to shared fix 0ca2a1b129bad18067407dcc118807b3ca93337a. The pinned marketplace packager contract passed. The shared full smoke_local_safe_regression_suite also passed at this exact Build/Base commit.
2026-08-12 19:42 [agent=codex] Artifact verification: package=Intermediate/Release/Marketplace/HorizonInteract/HorizonInteract-main-5.8.0-44-Marketplace.zip; sha256=f98e3da3b13c9087a20ea8d5921b90858179613bc11c1b4f4ea934c120b9a93d; bytes=59917; includedFileCount=23; forbidden .kano path count=0. Archive entries exactly equal manifest includedFiles, are unique, and match includedFileCount. Manifest hash and byte size match the artifact. Staged descriptor differs from source only by Installed=false to true and preserves Version=44, VersionName=5.8.0, EngineVersion=5.8.0. Attached manifest SHA-256=16730ef48a7fe8dca1e6bc53e20a20f2d02222b7770a097b194245ad021c5777.
2026-08-12 19:42 [agent=codex] Do Not Compliance: the legacy untracked artifact remains present and byte-identical at sha256=e8bb0ace3cb7083957a59767c7d2c3154110bf14d8b97140de951462735f1883; the new artifact used a previously absent ignored Intermediate path; no artifact publication, release tag mutation, shared packager implementation, recursive metadata cleanup, or outer aggregate gitlink mutation was performed. HID-TSK-0005 remains open for its broader Build/Base consumer validation scope and is not claimed complete here.
2026-08-12 19:42 [agent=codex] State: InProgress -> Review: Plugin cleanup, shared fix rollout, focused contract, independent review, and artifact/manifest/hash verification passed; ready for parent implementation commit.
2026-08-12 19:44 [agent=codex] Branch convergence: target=main; implementation_commit=b6acd80c587d70e914e1ab6a196f008b9a49a70a; reachable_from_target=true; remote_publication=origin/main; nested_gitlink=Build/Base@0ca2a1b129bad18067407dcc118807b3ca93337a,Plugins/HorizonInteract@3b872b6aa0dde0b6de3cdd433458c600d770c641. The independent outer Horizon aggregate remains intentionally untouched.
2026-08-12 19:44 [agent=codex] State: Review -> Done: Acceptance criteria satisfied: tracked plugin .kano metadata is removed and ignored, the canonical shared fix and plugin cleanup are pinned, the new non-overwriting artifact and attached manifest pass path/descriptor/hash parity checks, and the legacy artifact is preserved.
