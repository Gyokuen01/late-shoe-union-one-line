"""Write one stand-alone late excuse to the grader output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my left shoe unionized, demanded weekends off, "
    "and is holding the right one hostage."
)
MAX_CHARS = 200


def output_dir() -> Path:
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader_dir = Path("/output")
    if grader_dir.is_dir() or os.access("/", os.W_OK):
        return grader_dir
    return Path("output")


def validate(line: str) -> str:
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError("entry line must be 1 to 200 characters")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def main() -> None:
    text = validate(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    temporary = target_dir / "entry.txt.tmp"
    temporary.write_text(text + "\n", encoding="utf-8")
    temporary.replace(target)


if __name__ == "__main__":
    main()
