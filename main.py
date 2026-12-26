#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030 (make.fun entry).

Produces entry.txt in MAKEFUN_OUTPUT_DIR (or /output) holding the
one-line prediction. The gate runs before any write: non-blank,
single line, within the character cap. Writing is staged through a
temporary file and verified by reading the final file back.
"""
import os
import sys
from pathlib import Path

PREDICTION = (
    "In 2030 your fridge will judge your midnight snacks, your "
    "doorbell will gossip with the neighbours, and both will still "
    "need a software update."
)
MAX_LEN = 180  # competition cap, characters, newline excluded


def gate(line: str) -> str:
    if not line.strip():
        return "blank prediction"
    if len(line.splitlines()) != 1:
        return "prediction spans multiple lines"
    if len(line) > MAX_LEN:
        return f"{len(line)} chars exceeds {MAX_LEN}"
    return ""


def main() -> int:
    complaint = gate(PREDICTION)
    if complaint:
        print(f"gate: {complaint}", file=sys.stderr)
        return 1
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    final = directory / "entry.txt"
    scratch = directory / ".entry.scratch"
    scratch.write_text(PREDICTION + "\n", encoding="utf-8")
    scratch.chmod(0o644)
    os.replace(scratch, final)
    if final.read_bytes() != (PREDICTION + "\n").encode("utf-8"):
        print("error: bytes on disk differ from prediction", file=sys.stderr)
        return 1
    print(f"wrote {final} ({len(PREDICTION)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
