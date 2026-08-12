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
        r"Config\.MaxDuration\s*=\s*5\s*\*\s*60\s*;\s*//\s*5 minutes\b",
        automation,
        "Gauntlet MaxDuration must match the documented five-minute limit",
    )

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
    require(r"\bUnreal Engine 5\.8\b", agents, "AGENTS.md must identify Unreal Engine 5.8")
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
