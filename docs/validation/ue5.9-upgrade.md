# Unreal Engine 5.9 upgrade

Work item: `HUP-TSK-0018`.

The project and source plugin target UE 5.9. Project and Sonar versions are
`5.9.0.165`; the Android store version remains `165`. Build/Base stays pinned to
`a7c0cefc7daa14cbf6ee45f4138f8e4692475dc8`.

## Validation procedure

Run from the product root in Git Bash. Set the project identity explicitly when
the checkout directory has a different name. Override the engine only in this
process; an ambient `UNREAL_ENGINE_ROOT` can point to a different source engine.

```sh
export UNREAL_ENGINE_ROOT=H:/EpicGames/Installed/UE_5.9
export PROJECT_NAME=HorizonInteractDemo
export PROJECT_FILE="$(pwd)/HorizonInteractDemo.uproject"
export KANOBUILD_PROJECT_ROOT="$(pwd)"

pixi run --manifest-path Build/Base/pixi.toml python "$(pwd)/Build/Script/contracts/validate_ci_contract.py"
BUILD_GRAPH_TARGET=CompileEditorOnly pixi run --manifest-path Build/Base/pixi.toml build-win64-editor-development
KANOBUILD_GAUNTLET_TEST_SUITE=full KANOBUILD_GAUNTLET_ADDITIONAL_COMMAND_LINE='-NullRHI -NoSound' pixi run --manifest-path Build/Base/pixi.toml run-win64-editor-gauntlet-test-no-coverage
pixi run --manifest-path Build/Base/pixi.toml build-win64-standalone-development
```

Keep Unreal operations serialized across projects. Preserve the shared runner's
same-drive report mapping and explicit project identity. Keep the preferred
toolchain preflight and UBT log guards enabled. The `full` policy selects
`Plugin.HorizonInteract` with a 300-second default; the local Gauntlet node now
honors the routed `MaxDuration` value.

The C# automation project imports its generated per-project props when present,
resolves `UnrealEngineRoot` from `EngineDir` before the ambient fallback, and
detects an installed build from `Engine/Build/InstalledBuild.txt`.

## Collision configuration cleanup

The old `origin/main` configuration included two `+EditProfiles` entries that
made `UI` and `Pawn` ignore a custom `Player` channel. The project registers only
`Interactor` and `InteractObject`; no source or configuration registers or
redirects `Player`. UE rejected both edits and emitted missing-channel warnings.

Remove these dead edits instead of inventing a channel to suppress the warnings.
Keep the two registered channels and the valid `CharacterMesh` response to
`Pawn`. This cleanup requires no asset resave or lighting rebuild.

## Acceptance evidence

Validated on 2026-11-11 against `H:/EpicGames/Installed/UE_5.9` with the existing
Build/Base Pixi environment and preferred-toolchain guards enabled.

| Stage | Exit | Duration |
| --- | --- | --- |
| Visual Studio project generation | 0 | 10.56 s |
| Development editor compilation | 0 | 57.48 s |
| Final headless full suite after collision cleanup | 0 | 59.63 s |
| Final Development game build, cook, pak, stage, archive | 0 | 137.76 s |

The final `Plugin.HorizonInteract` report contains 18 successful tests, zero
warnings, failures, skipped tests, or unfinished tests. The final cook reports
zero errors and no missing `Player` channel warnings. Its ten warning entries
are eight cached lighting-transform mismatches, one legacy enum display-name
migration, and one replay of that enum warning. Assets were not resaved or
relit as part of this upgrade.

Local evidence is retained under `Intermediate/q59/`:

- `gen.log`, `editor.log`, and their `*-result.json` receipts.
- `tests-final.log`, `tests-final-result.json`, and `r2/Result/index.json`.
- `package-final.log`, `package-final-result.json`, and `artifact-hashes.json`.

The rebuilt, staged, and archived game executables have the same SHA-256:

```text
9a43f95ab6913401a03acabfee753f8fcdb88f8d47adee55ddf7cbe954906034
```

The Development archive is under
`Intermediate/BuildArtifacts/BuildPackage/Win64/dev-5.9/5.9.0.165.303/Development/Standalone`.
This acceptance does not include a Shipping plugin package, coverage collection,
or interactive visual validation.

Static CI-contract, metadata/XML, collision-config, and scoped whitespace checks
pass. The broad KOG hygiene check still finds seven unchanged legacy root scripts
tracked without executable bits and missing EOL attributes; this upgrade leaves
that existing repository-wide maintenance work untouched.
