"""pip_install_options.py - PCAP Module 1 guide to pip install flags (-U, --user, ==).

Key distinctions:
- '-U' (uppercase U, single dash) = Upgrade/Update (short for --upgrade).
- '--user' (double dash)          = Install for current user only (no admin needed).
- 'package==version' (double ==)  = Install an exact version instead of latest.

They are DIFFERENT options and can be combined:
    pip install -U --user package_name
"""

from importlib import metadata
import sys

commands = [
    ("Install latest (system-wide)", f"{sys.executable} -m pip install pygame"),
    ("Install latest (user only)", f"{sys.executable} -m pip install --user pygame"),
    ("Upgrade to latest (-U)", f"{sys.executable} -m pip install -U pygame"),
    ("Upgrade for user only (-U --user)", f"{sys.executable} -m pip install -U --user pygame"),
    ("Install exact version (==)", f"{sys.executable} -m pip install pygame==1.9.2"),
    ("Uninstall package", f"{sys.executable} -m pip uninstall pygame"),
]

print("=== pip install options cheat-sheet ===")
for label, cmd in commands:
    print(f"{label:35s} -> {cmd}")

# Check locally installed pip version (equivalent to checking version for '==')
print("\nCurrently installed pip version:", metadata.version("pip"))
