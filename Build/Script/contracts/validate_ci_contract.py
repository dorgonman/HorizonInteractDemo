#!/usr/bin/env python3
"""Validate HorizonInteractDemo's local UE and Jenkins consumer contract."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]


def read_text(relative_path: str) -> str:
    path = REPO_ROOT / relative_path
    if not path.is_file():
        raise AssertionError(f"missing required file: {relative_path}")
    return path.read_text(encoding="utf-8-sig")


def require(pattern: str, text: str, message: str) -> None:
    if re.search(pattern, text, flags=re.MULTILINE) is None:
        raise AssertionError(message)


def validate() -> None:
    automation = read_text("Build/Script/HorizonInteractDemo.Automation/HorizonInteractDemoTest.cs")
    require(
        r'Config\.MaxDuration\s*=\s*Context\.TestParams\.ParseValue\("MaxDuration",\s*300\)\s*;',
        automation,
        "Gauntlet MaxDuration must honor the routed timeout with a five-minute default",
    )

    require(
        r"\bclass\s+HorizonInteractDemoTest\b",
        automation,
        "product automation must define the HorizonInteractDemoTest Gauntlet node",
    )
    if re.search(r"\bExecCmds\b", automation):
        raise AssertionError("product Gauntlet node must not own the shared Automation command")
    require(
        r'AppConfig\.CommandLine\s*\+=\s*" -FORCELOGFLUSH"\s*;',
        automation,
        "product Gauntlet node must preserve FORCELOGFLUSH",
    )
    require(
        r'AppConfig\.CommandLine\s*\+=\s*" "\s*\+\s*AdditionalCommandLine\s*;',
        automation,
        "product Gauntlet node must separate and forward AdditionalCommandLine",
    )

    test_policy = read_text(".kano/kano_cpp_test_config.toml")
    expected_test_policy = """coverage.provider = "opencppcoverage"
coverage.modules = ["*HorizonInteract*.dll"]
coverage.required.sources = ["Plugins/HorizonInteract/Source/HorizonInteract"]
coverage.required.modules = ["*/UnrealEditor-HorizonInteract.dll"]

[test.suites]
full = "Plugin.HorizonInteract"

[test.required]
full = "HorizonInteract runtime regressions are required."

[test.timeout_seconds]
full = 300
"""
    if test_policy != expected_test_policy:
        raise AssertionError("product test policy must match the HorizonInteract full-suite contract")

    wrapper = read_text("Build/Script/win64/editor/test.sh")
    require(
        r'^\s*if\s+\[\[\s+"\$#"\s+-ne\s+0\s+\]\];\s+then\s*$',
        wrapper,
        "editor test wrapper must reject positional arguments",
    )
    require(r"^\s*exit\s+64\s*$", wrapper, "positional argument rejection must return usage status 64")
    require(
        r'^KANOBUILD_GAUNTLET_TEST_SUITE="\$\{KANOBUILD_GAUNTLET_TEST_SUITE:-full\}"\s*$',
        wrapper,
        "editor test wrapper must default to the full semantic suite",
    )
    require(
        r"^export\s+KANOBUILD_GAUNTLET_TEST_SUITE\s*$",
        wrapper,
        "editor test wrapper must export the semantic suite key",
    )
    require(
        r'^KANOBUILD_GAUNTLET_PACKAGE_REPORT_ROOT="\$\{KANOBUILD_GAUNTLET_PACKAGE_REPORT_ROOT:-\$\(build_project_root\)/Intermediate/EditorTestReport\}"\s*$',
        wrapper,
        "editor test wrapper must default to a short product-owned report root",
    )
    require(
        r"^export\s+KANOBUILD_GAUNTLET_PACKAGE_REPORT_ROOT\s*$",
        wrapper,
        "editor test wrapper must export the short report root",
    )
    runner_calls = re.findall(r"^\s*build_run_gauntlet_test[^\n]*$", wrapper, flags=re.MULTILINE)
    if len(runner_calls) != 1 or runner_calls[0].strip() != "build_run_gauntlet_test":
        raise AssertionError("editor test wrapper must invoke build_run_gauntlet_test exactly once without arguments")

    gitignore_lines = {line.strip() for line in read_text(".gitignore").splitlines()}
    required_kano_rules = {
        "/.kano/*",
        "!/.kano/backlog_config.toml",
        "!/.kano/kano_cpp_test_config.toml",
    }
    if not required_kano_rules.issubset(gitignore_lines):
        raise AssertionError(".gitignore must expose the tracked Kano config files through explicit rules")
    if ".kano/" in gitignore_lines:
        raise AssertionError(".gitignore must not hide all product-owned Kano configuration")

    config = read_text(".jenkins/config.groovy")
    validation_values = re.findall(
        r"^\s*bValidatePlugins\s*:\s*(true|false)\s*,",
        config,
        flags=re.MULTILINE,
    )
    if validation_values != ["true"]:
        raise AssertionError("product config must define exactly one enabled plugin-validation gate")
    require(
        r"['\"]Plugins/HorizonInteract/HorizonInteract\.uplugin['\"]",
        config,
        "product config must select the HorizonInteract descriptor",
    )

    jenkinsfile = read_text(".jenkins/Jenkinsfile")
    require(
        r"booleanParam\s+name:\s*['\"]bValidatePlugins['\"]\s*,\s*defaultValue:\s*true\b",
        jenkinsfile,
        "primary Jenkins entrypoint must expose enabled plugin validation",
    )
    require(
        r"^\s*bValidatePlugins\s*:\s*params\.bValidatePlugins\s*,",
        jenkinsfile,
        "primary Jenkins entrypoint must forward the plugin-validation gate",
    )

    agents = read_text("AGENTS.md")
    require(r"\bUnreal Engine 5\.9\b", agents, "AGENTS.md must identify Unreal Engine 5.9")
    require(
        r"^KANOBUILD_GAUNTLET_TEST_SUITE=full\s+\./Build/Script/win64/editor/test\.sh\s*$",
        agents,
        "AGENTS.md must document the named full-suite invocation",
    )
    for legacy_token in ("EXTRA_PARAMETERS", "AUTOMATION_TEST_FILTER", "-ExecCmds"):
        if legacy_token in agents:
            raise AssertionError(f"AGENTS.md must not document legacy test routing: {legacy_token}")

    required_tasks = (
        "build-win64-plugin-shipping",
        "build-win64-standalone-development",
    )
    pixi_manifest = read_text("Build/Base/pixi.toml")
    for task in required_tasks:
        command = f"pixi run --manifest-path Build/Base/pixi.toml {task}"
        if command not in agents:
            raise AssertionError(f"AGENTS.md must document the Pixi task: {task}")
        require(
            rf"^{re.escape(task)}\s*=",
            pixi_manifest,
            f"documented Pixi task does not exist: {task}",
        )

    require(
        r"^BUILD_GRAPH_TARGET=CompileEditorOnly\s+bash Build/Base/Script/platform/win64/editor/build_development.sh\s*$",
        agents,
        "AGENTS.md must select CompileEditorOnly for canonical editor acceptance",
    )
    require(
        r"^bash Build/Base/Script/platform/win64/plugin/build_shipping.sh\s*$",
        agents,
        "AGENTS.md must run canonical Shipping acceptance from the product root",
    )

    forbidden_guidance = (
        "./git_checkout_main.sh",
        "git checkout -f",
        "git pull",
    )
    for command in forbidden_guidance:
        if command in agents:
            raise AssertionError(f"AGENTS.md must not recommend destructive branch mutation: {command}")


def main() -> int:
    try:
        validate()
    except AssertionError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("OK: HorizonInteractDemo CI validation contract")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
