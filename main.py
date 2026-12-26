#!/usr/bin/env python3
# I Did Not Die, I Resigned: the houseplant hands in its notice.
# Rebuilt entry program; it emits exactly one sentence of excuse.
import os
from pathlib import Path

RESIGNATION = (
    "I didn't die while you were on holiday; I resigned after two weeks "
    "of being watered with your neighbour's optimism and one thimble."
)


def deliver_notice() -> Path:
    destination = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    destination.mkdir(parents=True, exist_ok=True)
    notice_file = destination / "entry.txt"
    notice_file.write_text(RESIGNATION + chr(10), encoding="utf-8")
    return notice_file


if __name__ == "__main__":
    deliver_notice()
