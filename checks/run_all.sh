#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
cd "$(dirname "$0")"
exec "${PYTHON:-python3}" -I -B - <<'PY'
"""Run serially. A wrong exception or an unexpected pass fails the replay.

Each program runs with -E -s -B so that environment variables and user site
packages are ignored and no bytecode is written. -I is not used for the
programs because overlap.py imports game.py and geometry.py from this folder.
Assertions must stay enabled.
"""
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys

suites = {
    "two_paths.py": ("bad-bypass", "bad-count"),
    "transfer.py": ("bad-repair",),
    "grid.py": ("bad-slice", "bad-switch"),
    "transcript.py": ("bad-sign", "bad-edge"),
    "game.py": ("bad-context", "two-sided"),
    "geometry.py": ("unequal-norm",),
    "overlap.py": (),
}
observed = []
for program, controls in suites.items():
    for case in ("", *controls):
        args = [sys.executable, "-E", "-s", "-B", program]
        if case:
            args.append(case)
        p = subprocess.run(args, capture_output=True)
        label = (program + (" " + case if case else "")).encode()
        if not case and p.returncode == 0 and not p.stderr:
            observed.append(b"PASS " + label + b"\n" + p.stdout)
        elif case and p.returncode == 1 and p.stderr:
            reason = p.stderr.splitlines()[-1]
            if not reason.startswith(b"AssertionError"):
                sys.stderr.buffer.write(p.stderr)
                sys.exit(f"Unexpected error in {program} {case}")
            observed.append(b"REJECT " + label + b"\n" + p.stdout + reason + b"\n")
        else:
            sys.stderr.buffer.write(p.stdout + p.stderr)
            sys.exit(f"Unexpected result from {program} {case} (exit {p.returncode})")
actual = b"".join(observed)
expected = Path("expected.txt").read_bytes()
if actual != expected:
    sys.stderr.writelines(unified_diff(expected.decode().splitlines(True),
                                      actual.decode().splitlines(True),
                                      "expected.txt", "actual"))
    sys.exit("Check transcript differs")
sys.stdout.buffer.write(actual)
PY
