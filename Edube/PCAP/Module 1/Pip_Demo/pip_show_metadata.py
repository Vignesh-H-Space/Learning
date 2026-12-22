"""pip_show_metadata.py - Demonstrates 'pip show <package>' and package metadata.

Lesson 1.4.1.12 key points:
- 'pip show package_name' inspects an INSTALLED package locally (no internet needed).
- The output comes from the package's own metadata (Name, Version, Summary, etc.).
- 'Requires:'     -> packages needed by this package.
- 'Required-by:'  -> installed packages that depend on this package.
"""

import subprocess
import sys
from importlib import metadata


def run_pip_show(package_name: str) -> None:
    print(f"=== Running: python -m pip show {package_name} ===")
    result = subprocess.run(
        [sys.executable, "-m", "pip", "show", package_name],
        capture_output=True,
        text=True,
    )
    print(result.stdout or result.stderr)


# 1. Classic lesson example: pip showing metadata about itself
run_pip_show("pip")

# 2. Reading the exact same metadata directly from Python's importlib.metadata
pip_meta = metadata.metadata("pip")
print("=== Reading 'pip' metadata via importlib.metadata ===")
print("Name   :", pip_meta["Name"])
print("Version:", pip_meta["Version"])
print("Summary:", pip_meta["Summary"])
print("Requires (dependencies):", metadata.requires("pip") or "None")
