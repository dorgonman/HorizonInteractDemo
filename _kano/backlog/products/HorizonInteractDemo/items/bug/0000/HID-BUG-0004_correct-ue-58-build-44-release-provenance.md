---
id: HID-BUG-0004
uid: 019fe4de-5bea-700f-b2d1-4b7c92494792
type: Bug
title: Correct UE 5.8 build 44 release provenance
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

The immutable-looking tag tag_release_5.8.0/44 points to plugin commit 16e71ea, whose descriptor has Version 40. The product pins a2903a5 one commit later, where Version changes to 44. git describe reports tag_release_5.8.0/44-1-ga2903a5, so the current build-44 source is not the tagged source.

# Goal

Establish truthful immutable provenance for the UE 5.8 build-44 product source and artifact without silently moving a published tag.

# Non-Goals / Do Not

Do not force-move or delete an existing remote tag. Do not publish a new marketplace artifact until source, parent, pipeline build, manifest, and hash evidence agree. Do not alter runtime behavior.

# Approach

Confirm remote tag publication and release policy, choose a corrected immutable tag or explicit provenance record, bind plugin and parent SHAs to Jenkins build and artifact manifest/hash, and validate descriptor Version 44 from the exact tagged source.

# Acceptance Criteria

The accepted provenance names exact plugin and parent commits, descriptor Version 44, Jenkins build, artifact manifest, and SHA-256. No published tag is silently moved. The corrected tag or approved equivalent is pushed and independently resolvable. Release notes explain the prior mismatch and the current canonical source.

# Risks / Dependencies

Remote tag state was not fetched during the audit and must be refreshed before mutation. Marketplace artifacts may already reference the mismatched tag. Tag correction requires release-owner confirmation if policy does not define a replacement naming convention.

# Worklog

2026-08-09 12:53 [agent=codex] Created item; Duplicate admission: query=tag_release_5.8.0 44 Version 40 release provenance; scope=HorizonInteractDemo and shared backlog exact search; candidates=HUP-TSK-0006; read=HUP-TSK-0006; decision=create; override=true; rationale=HUP-TSK-0006 records pipeline fanout evidence, but the product-owned tag points to Version 40 and requires a distinct immutable provenance correction.
2026-08-09 13:30 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:30 [agent=codex] State: Proposed -> Ready: Ready but not started; remote tag refresh and release-owner policy confirmation are explicit preconditions.
2026-08-12 18:00 [agent=codex] Provenance refresh: remote tag tag_release_5.8.0/44 remains at plugin 16e71eaa (descriptor Version 40). Jenkins Release/Publish #14 SUCCESS checked out product 2ddf20c8, which pins plugin a2903a5a (descriptor Version 44); marketplace manifest SHA-256 b5ab1e928960233d2a90543183f8e40b63079daf029dfb14b7d6a55937f15085 records a 60,471-byte package whose SHA-256 41b4af42e6630b2349c434ea192b37058f4d4bc73c3f62dfc603f479aed4cd63 matches the archived ZIP. The artifact includes two .kano files, and no authoritative replacement-tag naming policy exists. Correction remains decision-blocked pending release-owner approval of the exact immutable identity and historical-versus-clean artifact intent; no tag, ref, rebuild, upload, or publication action was taken.
