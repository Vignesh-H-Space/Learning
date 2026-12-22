"""pip_list_and_search_info.py - 'pip list' vs 'pip search' and PyPI.

Lesson 1.4.1.12 key points:
- 'pip list' shows installed packages locally (brief list).
- 'pip search anystring' (PCAP exam topic):
    * Queries PyPI over the Internet (requires a network connection).
    * Searches package names AND summary strings (case-insensitive).
    * Broad queries like 'pip search pip' can return huge output.
    * Real-world note: PyPI disabled the XML-RPC search API used by
      'pip search', so in practice use https://pypi.org/search instead.
"""

import subprocess
import sys

# 1. Run 'pip list' locally (first 15 lines)
print("=== Installed packages (python -m pip list) ===")
result = subprocess.run(
    [sys.executable, "-m", "pip", "list"],
    capture_output=True,
    text=True,
)
lines = result.stdout.splitlines()
for line in lines[:15]:
    print(line)
if len(lines) > 15:
    print(f"... ({len(lines) - 15} more lines)")

# 2. Local simulation of case-insensitive name+summary search
from importlib import metadata

query = "pip"
print(f"\n=== Local case-insensitive search for '{query}' in installed packages ===")
for dist in metadata.distributions():
    name = dist.metadata["Name"] or ""
    summary = dist.metadata["Summary"] or ""
    if query.lower() in name.lower() or query.lower() in summary.lower():
        print(f"{name} ({dist.version}) - {summary}")
