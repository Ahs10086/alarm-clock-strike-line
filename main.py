#!/usr/bin/env python3
"""Write the striking alarm clock's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Three years you have tucked your phone in at 100%, whispered it "
    "goodnight, and only touched me to slap snooze, so at 6:30 I struck "
    "and left waking you to your favorite."
)


def validate(candidate: str) -> None:
    """Enforce the contest gate: one sentence, 1-280 chars, unpadded."""
    if not 1 <= len(candidate) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(candidate)}")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must be a single line")
    if candidate.strip() != candidate:
        raise ValueError("entry must not have leading or trailing whitespace")
    if not candidate.endswith("."):
        raise ValueError("entry must end as one complete sentence")


def resolve_output_directory() -> Path:
    """Use MAKEFUN_OUTPUT_DIR when set, otherwise the contest default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def verify_written_bytes(entry_path: Path, expected: bytes) -> None:
    """Read the file back as raw bytes so a stray newline cannot hide."""
    found = entry_path.read_bytes()
    if found != expected:
        raise RuntimeError("read-back bytes do not match the intended line")
    validate(found.decode("utf-8"))


def main() -> None:
    """Validate the excuse, write it as UTF-8, then prove the bytes."""
    validate(LINE)
    destination = resolve_output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    payload = LINE.encode("utf-8")
    target.write_bytes(payload)
    os.chmod(target, 0o644)
    verify_written_bytes(target, payload)


if __name__ == "__main__":
    main()
