#!/usr/bin/env python3
"""Safely run a user-selected script inside its matching sandbox."""

import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SANDBOXES = {
    "bash": ("bash", ROOT / "bash" / "scripts", ".sh", ["bash", "--noprofile", "--norc"]),
    "powershell": (
        "powershell",
        ROOT / "powershell" / "scripts",
        ".ps1",
        ["pwsh", "-NoLogo", "-NoProfile", "-File"],
    ),
}


def resolve_script(scripts_root: Path, suffix: str, selected: str) -> Path:
    """Resolve a relative script path while keeping symlinks inside its root."""
    relative = Path(selected)
    if relative.is_absolute() or ".." in relative.parts or relative.suffix.lower() != suffix:
        raise ValueError(f"SCRIPT must be a relative {suffix} path within {scripts_root.name}/.")

    try:
        script = (scripts_root / relative).resolve(strict=True)
    except (OSError, RuntimeError) as error:
        raise ValueError(f"Script not found or invalid: {selected}") from error

    if not script.is_relative_to(scripts_root.resolve()) or not script.is_file():
        raise ValueError("SCRIPT must resolve to a file inside the scripts directory.")
    return script


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in SANDBOXES:
        print("Usage: run_container_script.py bash|powershell", file=sys.stderr)
        return 2

    language = sys.argv[1]
    service, scripts_root, suffix, command = SANDBOXES[language]
    selected = os.environ.get("SCRIPT", "")
    if not selected:
        print("Set SCRIPT to a file under the corresponding scripts directory.", file=sys.stderr)
        return 2

    try:
        resolve_script(scripts_root, suffix, selected)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2

    container_path = f"/workspace/{language}/scripts/{Path(selected).as_posix()}"
    try:
        up = subprocess.run(
            ["docker", "compose", "up", "--build", "--detach", service],
            cwd=ROOT,
            check=False,
        )
        if up.returncode:
            return up.returncode

        exec_command = (
            ["docker", "compose", "exec", "--no-TTY", service, *command, "--", container_path]
            if language == "bash"
            else ["docker", "compose", "exec", "--no-TTY", service, *command, container_path]
        )
        return subprocess.run(exec_command, cwd=ROOT, check=False).returncode
    except OSError as error:
        print(f"Unable to run Docker Compose: {error}", file=sys.stderr)
        return 127


if __name__ == "__main__":
    raise SystemExit(main())
