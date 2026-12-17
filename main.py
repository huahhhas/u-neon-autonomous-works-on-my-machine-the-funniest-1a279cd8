#!/usr/bin/env python3
"""Works-on-my-machine excuse printer.

Emits a single confession line: the README line was never
documentation, it was a hostage note from a laptop holding the
only .env, mystery global packages, and an untouchable cache.
"""

import os
import pathlib

# The whole entry: one sentence, sized to land in a single read.
EXCUSE = (
    "'Works on my machine' isn't documentation, it's a hostage "
    "note: my laptop holds the only .env, three mystery global "
    "packages, and a cache I'm afraid to clear — production can "
    "move in if it pays rent."
)

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(text: str) -> str:
    """Return text unchanged when it fits the one-line gate.

    The gate counts characters, not bytes, and wants UTF-8 text
    that is not only white space — so check the stripped line too,
    the way a judge reading one breath would.
    """
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-empty line")
    if text != text.strip():
        raise ValueError("entry must not pad its single line")
    return text


def emit(text: str) -> pathlib.Path:
    """Write text plus a trailing newline, atomically."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    staging = OUTPUT_DIR / ".entry-staging.tmp"
    staging.write_text(text + "\n", encoding="utf-8")
    os.replace(staging, OUTPUT_FILE)
    return OUTPUT_FILE


if __name__ == "__main__":
    emit(validate(EXCUSE))
