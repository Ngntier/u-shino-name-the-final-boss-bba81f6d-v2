"""Entry for make.fun's "Name the Final Boss" bounty.

Writes one original final-boss name to entry.txt.

The name is assembled from its two words and validated against the
competition gate (1-60 characters, 1-3 words) before anything is written,
so a bad name can never reach the grader.
"""

import os

_TITLE = "The"
_EPITHET = "Unfinished"


def boss_name() -> str:
    """Assemble the final-boss name from its parts."""
    return " ".join(word for word in (_TITLE, _EPITHET) if word)


def validate(name: str) -> None:
    """Enforce the competition gate: 1-60 chars, 1-3 words, not blank."""
    if not name or name != name.strip():
        raise ValueError("boss name must not be blank or padded")
    if not 1 <= len(name) <= 60:
        raise ValueError(f"boss name must be 1-60 chars, got {len(name)}")
    if not 1 <= len(name.split()) <= 3:
        raise ValueError("boss name must be 1-3 words")


def main() -> None:
    name = boss_name()
    validate(name)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(name)


if __name__ == "__main__":
    main()
