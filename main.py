"""Write one stand-alone late excuse to the grader output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my left shoe unionized, demanded weekends off, "
    "and is holding the right one hostage."
)


def output_dir() -> Path:
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader_dir = Path("/output")
    if grader_dir.is_dir() or os.access("/", os.W_OK):
        return grader_dir
    return Path("output")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
