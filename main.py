"""Emit the competition entry from line.txt to entry.txt for make.fun grading."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw_dir)


def main() -> None:
    """Copy line.txt bytes deterministically into the output directory."""
    # Anchor to __file__ because the grader may invoke this script from another cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    # Copy exact UTF-8 bytes so output is deterministic across locales and platforms.
    entry_bytes = source_path.read_bytes()
    output_path.write_bytes(entry_bytes)
    # Set mode 0644 so any grading user can read entry.txt regardless of umask.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
