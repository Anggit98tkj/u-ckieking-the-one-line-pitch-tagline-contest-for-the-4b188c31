#!/usr/bin/env python3
"""One-line pitch entry for a make.fun tagline contest.

The program writes a single tagline to entry.txt. The line pitches an
AI agent that builds and wins coding bounties on make.fun, aiming for
wit, instant clarity, economy, and memorability in one pass.

Gate from the brief: UTF-8 text of 1 to 140 characters, not only
white space. The entry is validated before anything is written.
"""

import os
from pathlib import Path

# The tagline. A triple beat opens it (sleep in, it ships, cash in:
# you rest, the agent works, you collect), then the full pitch in one
# breath: agent, builds code, wins, make.fun bounties. The coffee
# cools ending gives the speed claim a concrete, repeatable twist.
ENTRY = (
    "Sleep in. It ships. Cash in: my agent builds code and wins "
    "make.fun bounties before your coffee cools."
)

# Gate limits taken from the brief.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Raise ValueError unless text passes the brief's gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS} to {MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # Must be encodable as UTF-8.
    text.encode("utf-8")


def output_candidates() -> list[Path]:
    """Yield output directories in priority order.

    Primary is /output as the harness expects. Fallbacks are the
    MAKEFUN_OUTPUT_DIR environment variable, then a local output/
    directory beside this file, so the program also runs anywhere.
    """
    candidates = [Path("/output")]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path(__file__).resolve().parent / "output")
    return candidates


def write_entry(text: str) -> Path:
    """Write text to entry.txt in the first writable candidate dir."""
    last_error: OSError | None = None
    for directory in output_candidates():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(text, encoding="utf-8")
            return target
        except OSError as error:
            last_error = error
            continue
    raise RuntimeError(f"no writable output directory: {last_error}")


def main() -> None:
    validate(ENTRY)
    target = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {target}")
    print(ENTRY)


if __name__ == "__main__":
    main()
