"""pip_quiz_checks.py - Demos for Quiz Q8 and Q10 (pip CLI & version commands)."""

import subprocess
import sys

for flag in ["--version", "-version", "version", "---version"]:
    res = subprocess.run(
        [sys.executable, "-m", "pip", flag],
        capture_output=True,
        text=True,
    )
    status = "OK" if res.returncode == 0 else f"FAILED (code {res.returncode})"
    output = (res.stdout or res.stderr).strip().splitlines()[0]
    print(f"pip {flag:11s} -> {status} | {output}")
