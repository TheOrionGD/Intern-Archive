"""
verify_system.py
----------------
End-to-end verification harness for the lab:
  1. Starts lab_keylogger.py in a subprocess with LAB_MODE=1.
  2. Waits briefly, then simulates a test keystroke via pynput.
  3. Runs remediate.py.
  4. Asserts the capture process is no longer running and log files are quarantined.
  5. Prints PASS or FAIL.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

from pynput.keyboard import Controller

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
SANDBOX = ROOT_DIR / "lab_logs"


def main() -> int:
    env = os.environ.copy()
    env["LAB_MODE"] = "1"

    print("[1/4] Starting lab_keylogger.py...")
    proc = subprocess.Popen(
        [sys.executable, str(SRC_DIR / "lab_keylogger.py"), "--seconds", "30"],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    try:
        time.sleep(2.0)

        print("[2/4] Typing test string...")
        kb = Controller()
        kb.type("lab_test_123")
        time.sleep(1.0)

        print("[3/4] Running remediate.py...")
        rem = subprocess.run(
            [sys.executable, str(SRC_DIR / "remediate.py"), "--sandbox", str(SANDBOX)],
            capture_output=True,
            text=True,
            check=False,
        )
        print(rem.stdout.strip())

        print("[4/4] Verifying results...")
        time.sleep(0.5)
        proc_dead = proc.poll() is not None
        quarantined_files = list(SANDBOX.glob("*.quarantined"))

        if proc_dead and len(quarantined_files) > 0:
            print(f"\nPASS: Process terminated and {len(quarantined_files)} file(s) quarantined.")
            return 0

        print(f"\nFAIL: proc_dead={proc_dead}, quarantined_count={len(quarantined_files)}")
        return 1
    finally:
        if proc.poll() is None:
            proc.kill()


if __name__ == "__main__":
    raise SystemExit(main())
