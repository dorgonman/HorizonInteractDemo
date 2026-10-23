---
id: HID-TSK-0005
uid: 019fe4de-e0ce-7001-856f-230f60354047
type: Task
title: Review and roll the UE 5.8 Build Base automation delta
state: Review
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
updated: 2026-10-05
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

Remote readback on 2026-10-05 identifies HorizonInteractDemo main at 15466ab57d4e8b3bfea1e57aaf201dfdf05d5c96, with Build/Base 0c5a0a9f4ac232e21ec6d0caa2d1983845a22b50 and plugin 3b872b6aa0dde0b6de3cdd433458c600d770c641. The shared remote main is the same 0c5a0a9f commit and contains the HUP-BUG-0026 current-run coverage gate, b0b7604f node discovery, and 2cbad4b editor-only routing. Published feature continuation 7034ca2560f72c5d0be9d456517f42ce06ec65a2 contains the existing product semantic-suite policy and plugin ea47eb6c49badeec5567ff413522eb7e77b8897c with 18 cases. The 2026-10-03 canary validates 7034ca25 only; product main still needs the minimum policy/plugin integration and its own final acceptance. The old shared-convergence blockers are superseded by verified source and publication evidence. Original checkout Git metadata is missing; integration uses a fresh isolated clone without changing the original files.

# Goal

Publish a reproducible HorizonInteractDemo main version that combines the reviewed shared fixes, existing HID semantic-suite and coverage policy, and completed 18-case test foundation, then close this original task after final-combination acceptance and remote readback.

# Non-Goals / Do Not

Do not replay shared fixes, downgrade Build/Base, reopen HID-TSK-0002, change runtime APIs or multi-controller gameplay, mix HID-ISS-0001 or HID-BUG-0004 decisions into this task, move release tags, publish marketplace artifacts, change live Jenkins, delete other branches, or modify original untracked artifacts/CI repositories. Do not bypass project-local test-node admission or change global PATH. Run UAT sequentially and preserve other evidence.

# Intent Amendments

- timestamp: 2026-08-20T05:07:23Z
  author: codex
  state: Ready
  applies_to: Context, Non-Goals / Do Not, Approach, Risks / Dependencies
  reason: Repository and shared-pipeline state advanced after ticket creation, while live consumer acceptance exposed unresolved shared transport and discovery defects.
  correction: Rewrite and continue. Treat the historical fc71a816-to-0ca2a1b rollout as already delivered by HID-TSK-0006. Keep HID-TSK-0005 open for product-owned semantic suite policy and final consumer validation. Reactivate HUP-BUG-0018 for Windows argv convergence and cwd-independent project-local Gauntlet node discovery, converge that shared fix to main, then pin and validate the final shared revision. HUP-BUG-0019, not the stale HUP-BUG-0017 reference, owns and has delivered marketplace .kano exclusion.
  follow_up: Clarify Ready fields directly when this changes executable scope; otherwise keep as amendment evidence.

- timestamp: 2026-10-05T07:10:00Z
  author: codex
  state: Blocked
  applies_to: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
  reason: The human supplied current 2026-10-03 delivery evidence and explicitly directed this original product task. Fresh 2026-10-05 remote/source verification confirms the old shared-convergence dependency is obsolete while main product policy and plugin integration remain incomplete.
  correction: Human-authorized 2026-10-05 reactivation outcome: refresh and continue HID-TSK-0005 for product integration and final acceptance. Shared fixes have already been published; verify and reuse current shared main instead of replaying HUP-BUG-0026 or waiting on stale August convergence assumptions. Preserve original ticket history and HID-TSK-0002 dedicated-branch delivery. Integrate the minimum policy/wrapper/plugin-pin difference from published 7034ca25 into current product main, validate the exact committed combination through canonical wrappers with 18 existing cases and fresh hash-bound coverage, then publish/read back main before closure. HUP-BUG-0024 tracking uncertainty remains separate from verified source. All stated non-goals remain in force.
  follow_up: Refresh the Ready fields and run final acceptance on the committed product combination.

# Approach

Verify actual remote identities, current main refs, ancestry and patch/source subsumption before selecting shared inputs. Run the existing focused shared contracts. Import only the published product wrapper, node, policy, contract, documentation, plugin gitlink, and original task histories from 7034ca25; preserve current Jenkins configuration and unrelated issue/bug records. Refresh this task's current fields while keeping historical worklogs and the dedicated-branch HID-TSK-0002 delivery unchanged. Commit the reviewed product integration through KOG. On that exact combination, run the canonical CompileEditorOnly wrapper to UBT, required full semantic automation with current-run coverage provenance, and Win64 Shipping BuildPlugin sequentially. Verify source/binary/input identities and report hashes, publish the accepted main target without force, read back the exact refs/gitlinks, then record closure evidence through KOB.

# Acceptance Criteria

The selected Build/Base is the verified shared-main revision containing current-run coverage, project-local node discovery/routing, and CompileEditorOnly editor graph routing; existing focused contracts pass without shared replay. Product policy requires full -> Plugin.HorizonInteract, a nonempty required reason, a 300-second budget, and exact plugin DLL/source anchors. The final committed integration's canonical editor build reaches UBT through CompileEditorOnly and passes. Its actual wrapper resolves HorizonInteractDemoTest without another product or BootTest fallback and reports the unchanged 18 unique cases as 18/18 PASS with no failures, skips or not-run cases. Required coverage is usable for this run, exact plugin module/source, current revision/run identity, and verified output hashes. Sequential Win64 Shipping BuildPlugin passes. Actual Demo/Plugin/Build/Base execution inputs match the committed gitlinks. Main publication and independent remote readback succeed before closing HID-TSK-0005. Original IDs/UIDs and dedicated-branch delivery history are preserved; no excluded scope changes.

# Risks / Dependencies

Fresh isolated compilation may require installed UE 5.8 toolchain and short certified report/coverage paths. UAT/UBT/provider occupancy must be checked and operations serialized. The 7034ca25 report cannot validate the new main integration. HUP-BUG-0024 central exact-ID/UID tracking remains unresolved; original UID=01a01e01-61a4-7006-9324-24b862daf2dc is preserved from its historical record, and source ancestor 2cbad4b establishes the implemented routing. Do not create a duplicate or treat lookup failure as a missing fix. Original product Git metadata is unavailable, so preserve that checkout and use authoritative remote inputs. Current-run provenance records invocation revision/identity; final evidence must separately record compiled binary identities. Backlog links may remain unresolved across the product-local HID registry and shared HUP registry.

# Final Acceptance — 2026-10-05

Accepted implementation: `191edc240e2058181e46248ec3ba95413f9eb77d`.
Plugin: `ea47eb6c49badeec5567ff413522eb7e77b8897c`; Build/Base: `0c5a0a9f4ac232e21ec6d0caa2d1983845a22b50`.
The current shared main already contains the reviewed fixes; no replay or pin change was made.

| Gate | Command / evidence | Result |
| --- | --- | --- |
| Product contract | `python Build/Script/contracts/validate_ci_contract.py` | PASS |
| Shared routing | `pixi run --manifest-path Build/Base/pixi.toml gauntlet-test-routing-contract` | PASS |
| Native coverage | `pixi run --manifest-path Build/Base/pixi.toml native-coverage-usability-contract` | PASS |
| Installed staging | `pixi run --manifest-path Build/Base/pixi.toml installed-build-project-staging-root-contract` | PASS |
| Current-run coverage | `bash Build/Base/Script/contracts/coverage_repeated_run_contract_test.sh <BaseRoot> <FreshEvidenceRoot>` | 149/149 PASS |
| Editor | `BUILD_GRAPH_TARGET=CompileEditorOnly bash Build/Base/Script/platform/win64/editor/build_development.sh` | UBT reached; UAT 0; metadata `191:191edc2` |
| Automation | `KANOBUILD_GAUNTLET_ADDITIONAL_COMMAND_LINE='-NullRHI -NoSound' ./Build/Script/win64/editor/test.sh` | `HorizonInteractDemoTest -> Plugin.HorizonInteract`; 18/18 PASS; no warnings, failures or not-run cases |
| Coverage | Run `f9649a11a76942209777a03c317fd917`, revision `191:191edc2` | usable; exact plugin DLL/source; plugin 1165/1367 lines; all four output hashes verified |
| Shipping | `bash Build/Base/Script/platform/win64/plugin/build_shipping.sh` | Win64 Shipping UBT and BuildPlugin PASS; UAT 0; metadata `191:191edc2` |
| Inputs | Pinned source refs, seven unchanged binary/module/target hashes, 21 packaged source hashes | PASS |
| Publication/readback | Authorized target under review: product `main` | PENDING explicit approval after automatic review rejection |

Durable receipt: [2026-10-05-acceptance.json](../../../evidence/HID-TSK-0005/2026-10-05-acceptance.json).
Local full artifacts: `D:\_work\_Horizon\_integration\hid5-evidence-20261005`.

Coverage Cobertura SHA-256: `77c9bd775961c7428879a450de6f24177fda5df94e01643f6bcf464625709599`.
Accepted plugin DLL SHA-256: `3495b1c0a34f3f777e9519f9696739dca1ed42f7be65034ec2441b5173c5982a`.

Acceptance is headless and measures line coverage; branch coverage is unmeasured (0/0).
The initial rendered run at `278399a` exhausted the 300-second budget during startup and is preserved as failed evidence. It is not used for acceptance.
KOB's native write lock remains unavailable; file-first updates preserve the original UID, and native Ready/UID checks pass.
HUP-BUG-0024 exact-ID/UID tracking remains unresolved; its original identity is preserved and source routing is verified separately.
Original checkout Git metadata remains missing; its files and untracked artifacts were left untouched.
This receipt and review transition change backlog documentation only. Their later commit does not replace the execution revision; recorded runtime source trees and gitlinks must remain identical to the accepted implementation.

# Worklog

2026-08-09 12:53 [agent=codex] Created item; Duplicate admission: query=Build Base 27 commits UE 5.8 automation delta gitlink; scope=HorizonInteractDemo and shared backlog exact search; candidates=HUP-TSK-0008; read=HUP-TSK-0008; decision=create; override=true; rationale=HUP-TSK-0008 owns shared pipeline metadata; this product task owns reviewing and adopting the exact consumer gitlink with local validation.
2026-08-09 13:31 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-09 13:31 [agent=codex] State: Proposed -> Ready: Ready and queued. Current HID-BUG-0001 validation recorded the wrapper misresolution as direct evidence; no gitlink update is included in the active Bug.
2026-08-09 13:34 [agent=codex] Observed consumer evidence during HID-BUG-0001 validation: Build/Script/win64/editor/test.sh resolved configured node HorizonUIPluginDemoTest, found no project-local candidate, used engine BootTest, then failed with ExitCode 152 because the editor build source could not resolve HorizonInteractDemoEditor.target. Direct UBT plus UnrealEditor-Cmd automation succeeded, isolating this as wrapper/Build Base wiring rather than a plugin source failure.
2026-08-20 13:07 [agent=codex] Intent Amendment appended: Repository and shared-pipeline state advanced after ticket creation, while live consumer acceptance exposed unresolved shared transport and discovery defects. | Clarify Ready fields directly when this changes executable scope; otherwise keep as amendment evidence.
2026-08-20 13:07 [agent=codex] Updated Ready fields: Context, Goal, Non-Goals / Do Not, Approach, Acceptance Criteria, Risks / Dependencies
2026-08-20 14:37 [agent=codex] State: Ready -> InProgress: Implementation started after the shared routing repair was validated and published. Apply the product-owned semantic suite policy, wrapper, Gauntlet node, documentation, and contract updates; use the exact shared feature SHA for local validation while keeping shared-main convergence as the final gitlink gate. [Ready gate validated]
2026-08-20 16:06 [agent=codex] Live validation evidence: direct incremental source-engine UBT rebuilt HorizonInteractDemoEditor and aligned Engine, XRBase, product, and HorizonInteract module BuildIds to d3fa4e3c-3951-43fb-ae47-e0ef4df71d39 without Clean. The default editor wrapper with Microsoft coverage selected HorizonInteractDemoTest and transported exactly one Plugin.HorizonInteract ExecCmds, but the UnrealEditor child exited -1 before creating a log; UAT returned 152 and authoritative count was zero. An isolation rerun of the same full semantic suite with KANOBUILD_GAUNTLET_ENABLE_COVERAGE=false passed with index.json evidence: discovered=12, executed=12, matched=12, succeeded=12, failed=0, notRun=0. Sequential pixi build-win64-plugin-shipping then passed. Keep InProgress: default coverage still needs a shared owner fix, and validated Build/Base 7be93d7 is not yet on shared main, so the gitlink remains excluded.
2026-08-20 17:02 [agent=codex] Product delivery evidence: implementation_commit=0d56dc28c84227836a51810b266e2ef5d822b3c6; branch=codex/hid-tsk-0005-semantic-suite; remote_publication=origin/codex/hid-tsk-0005-semantic-suite@0d56dc28c84227836a51810b266e2ef5d822b3c6. The default zero-argument wrapper explicitly selected OpenCppCoverage and Plugin.HorizonInteract, then passed authoritative evidence discovered=12, executed=12, matched=12, succeeded=12, failed=0, notRun=0. Native coverage was usable with required source Plugins/HorizonInteract/Source/HorizonInteract and module *UnrealEditor-HorizonInteract*: lines=695/1028, plugin line-rate=0.6764, cobertura_sha256=51CFE0C33398C257B102E15663CDB2642A9DE233E642B5DFA25987789D89442B. Sequential Win64 Shipping BuildPlugin passed; the pre-existing release ZIP remained size=60023 and sha256=E8BB0ACE3CB7083957A59767C7D2C3154110BF14D8B97140DE951462735F1883. The combined shared canary also recorded the Microsoft source-engine failure as status=process_failed_before_automation_ready, UAT=152, editorProcessLaunched=42.877s, firstEditorLog=212.519s, automationReady=null; HUP-BUG-0021 is the related provider owner. HUP-BUG-0020 argv transport retained exactly one ExecCmds, and HUP-BUG-0023 rejected managed-only coverage. The Build/Base gitlink remains intentionally excluded pending shared-main convergence.
2026-08-20 17:05 [agent=codex] Coverage identity correction: the broad required-module glob recorded above could also match UnrealEditor-HorizonInteractDemo.dll. It is superseded by the exact plugin DLL glob */UnrealEditor-HorizonInteract.dll in follow-up commit fbc78f8f031b20a7e97c699cc7ff554c18a436eb, published at origin/codex/hid-tsk-0005-semantic-suite. The existing 1028-line Cobertura artifact was revalidated fail-closed with required source Plugins/HorizonInteract/Source/HorizonInteract and the strict module glob: status=usable, lines=695/1028, missing_modules=none, missing_sources=none. Effective product branch head=fbc78f8f031b20a7e97c699cc7ff554c18a436eb.
2026-08-20 17:05 [agent=codex] State: InProgress -> Blocked: Blocked convergence: product branch codex/hid-tsk-0005-semantic-suite@fbc78f8f031b20a7e97c699cc7ff554c18a436eb is validated and published, but the final Build/Base gitlink cannot be committed until reviewed repairs HUP-BUG-0018@7be93d7b7e68a49cdabad47ed505bc0eb7ab2db6 and HUP-BUG-0024@c1520850a0263712dc8f9c280a6c1832811550cb converge into one shared-main descendant. HUP-BUG-0021 remains related to Microsoft source-engine coverage startup; explicit OpenCppCoverage product policy passes and is not a blocker. Next: integrate the two shared repairs, update the gitlink, rerun final editor coverage and Shipping, and record target-branch reachability.
2026-08-20 17:07 [agent=codex] Backlog validation: dashboard refresh completed and UID validation passed for all 10 HorizonInteractDemo items. Link validation remains non-green because this product-local registry contains only HID while item text records real cross-product HUP references; current unresolved references are HID-TSK-0005 -> HUP-BUG-0017/0018/0019 and HID-TSK-0006 -> HUP-BUG-0017/0019. No frontmatter relation was fabricated and no cross-root registry expansion was made in this ticket.
2026-08-30 22:43 [agent=codex] [model=openai/gpt-5.6-sol] Reactivation Review outcome: continue as-is. Fresh shared-main audit on 2026-08-30 confirms Build/Base origin/main@10c8a44d1d42614b69f8b500f3bfb954a9029f51 contains HUP-BUG-0025 but contains neither HUP-BUG-0018@7be93d7b7e68a49cdabad47ed505bc0eb7ab2db6 nor HUP-BUG-0024@c1520850a0263712dc8f9c280a6c1832811550cb; both remain non-ancestor patches under git cherry. Product evidence at codex/hid-tsk-0005-semantic-suite@fbc78f8f031b20a7e97c699cc7ff554c18a436eb remains valid. Keep Blocked; do not expand HUP scope or pin side-branch-only shared commits.
2026-08-31 03:10 [agent=sisyphus] [model=openai/gpt-5.6-sol] Fresh bounded consumer evidence (2026-08-31): the product wrapper executed on detached Build/Base 7be93d7b7e68a49cdabad47ed505bc0eb7ab2db6, not on shared origin/main. After an incremental HorizonInteractDemoEditor rebuild aligned module BuildIds, the required full suite reported discovered=18, executed=18, matched=18, succeeded=18, failed=0, and UAT ExitCode=0. A clean isolated report-root rerun produced parseable OpenCppCoverage evidence with the exact UnrealEditor-HorizonInteract.dll package, plugin source root, 1181/1369 lines, and status=usable; the CI contract passed. Sequential Win64 Shipping BuildPlugin completed with ExitCode=0, and the preserved release ZIP remained sha256=e8bb0ace3cb7083957a59767c7d2c3154110bf14d8b97140de951462735f1883. This does not satisfy final convergence: the outer parent gitlink was not changed, Build/Base origin/main remains 10c8a44d1d42614b69f8b500f3bfb954a9029f51, and the required 7be93d7/c152085 shared-main descendant is still absent. State remains Blocked; no shared implementation, side-branch pin, Jenkins change, or HUP scope expansion was performed.
2026-08-31 03:13 [agent=sisyphus] [model=openai/gpt-5.6-sol] Validation limitation: the first passing 18-test run reused the default Intermediate/EditorTestReport coverage directory and OpenCppCoverage produced one malformed class attribute; shared post-processing emitted XML parse tracebacks but returned the UAT success code, leaving stale summary/usability files. A second run against a newly absent isolated report root produced valid fresh XML, summary, required-test evidence, and strict source/module anchors. This is recorded as a repeated-local-run report-hygiene observation only; no shared Build/Base fix or new HUP scope is claimed in this closure wave.

2026-10-05 15:10 [agent=codex] Reactivation review: rewrite and continue. Refreshed the original item after reviewing current product main, published continuation, live shared main, and the October 3 evidence. The original HUP-BUG-0024 ID/UID remains a tracking limitation, not a source blocker. KOB intent-amend failed before item write with canonical_write_revision_parent_create_failed, then canonical_write_revision_lock_failed after precreating the product cache; direct native and escalated invocations also failed. Used the file-first fallback to preserve the original UID and append the intent correction; KOB read-only Ready validation remains available.
2026-10-05 15:10 [agent=codex] State: Blocked -> InProgress: final product integration and acceptance authorized by the October 5 user request. Shared fixes are present on current main; preserve the current Build/Base pin and import only the published product policy, test foundation pin, and historical dedicated-branch records. Validation and target-main publication/readback are required before Done.
2026-10-05 15:22 [agent=codex] Initial acceptance at implementation commit 278399a: CompileEditorOnly reached UBT and built the product/plugin successfully; focused routing and native usability contracts passed, repeated-run coverage contract passed 149/149. The default rendered automation run 3189c66a8af34b1f9addee2f826c9cc7 timed out at 300 seconds before test execution; it is failed evidence, not accepted coverage. Keep the same 18 cases and five-minute budget; retry through the unchanged product wrapper with supported -NullRHI -NoSound options and fresh coverage. Named Base Pixi tasks select Base cwd for VCS metadata; update product guidance to invoke the identical canonical wrappers from product cwd, retaining their existing Pixi activation. No shared source change or metadata override is used. Final acceptance must bind the next committed documentation/contract correction.

2026-10-05 15:34 [agent=codex] State: InProgress -> Review: all final build/test/coverage gates passed on committed implementation 191edc240e2058181e46248ec3ba95413f9eb77d. Independent artifact audit confirmed all 18 existing cases, exact source/module coverage, current-run hashes, and unchanged editor binaries; Shipping passed and all 21 packaged source files match the pinned plugin. Automatic approval review rejected the native KOG push to main because trusted user context did not explicitly approve this exact publication. No push occurred; publication/readback and Done remain pending user approval. Added a durable hash-bound receipt and refreshed related derived views through the documented file-first fallback.
