"""Replay the recorded post-review checks. No new model calls or scoring."""
import json
from pathlib import Path
import subprocess
import sys

RUN = Path(__file__).resolve().parent / "runs" / "2026-11-07-four-arm"
CASES = ("unicode_0x2028", "unicode_0x85", "invalid_constant_NaN",
         "invalid_constant_Infinity", "invalid_constant_-Infinity")
ARMS = ("basic", "dev_team", "superpowers", "ecc")


def replay(arm):
    result = subprocess.run(
        [sys.executable, "-IB", str(RUN / "posthoc_probe.py"),
         str(RUN / f"bugfix-{arm}" / "app.py")],
        capture_output=True, check=True, text=True, timeout=10,
    )
    rows = json.loads(result.stdout)
    if (tuple(row["case"] for row in rows) != CASES
            or any(type(row["passed"]) is not bool for row in rows)):
        raise ValueError(f"Unexpected probe output for {arm}")
    return [row["passed"] for row in rows]


if __name__ == "__main__":
    print("Archived JSONL fixes | post-review cases only | 2026-11-07")
    print("case".ljust(29), *(arm.rjust(12) for arm in ARMS))
    outcomes = [replay(arm) for arm in ARMS]
    for name, row in zip(CASES, zip(*outcomes)):
        print(name.ljust(29), *(("pass" if ok else "FAIL").rjust(12) for ok in row))
    print("passed".ljust(29), *(f"{sum(col)}/{len(CASES)}".rjust(12) for col in outcomes))
    print("These five checks were added AFTER review. Original suite: 58/58 for all arms.")
