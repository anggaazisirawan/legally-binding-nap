"""Negotiating with a machine that has never once accepted a bribe.

The alarm offers exactly one currency, nine minutes, and it charges
interest in guilt. This entry treats the snooze button as a contract
signing: both parties pretend the terms were ever up for discussion.
"""

import os
from pathlib import Path

# The bargain, in the order a half-asleep brain actually assembles it:
# surrender first, posture second, legal fiction last.
OFFER = "Okay, deal: you stop screaming"
CONCESSION = "I sit up like a person"
FINE_PRINT = "we both pretend these next nine minutes are a legally binding nap"
MAX_CHARS = 160


def mutter() -> str:
    line = f"{OFFER}, {CONCESSION}, and {FINE_PRINT}."
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line:
        raise ValueError("one line means one line")
    return line


def emit() -> Path:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(mutter() + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    written = emit()
    print(f"snooze contract filed at {written} ({len(mutter())} chars)")
