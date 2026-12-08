"""Write the GPS one-liner entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Recalculating. I have confidently guided us somewhere neither of us "
    "can pronounce; in 400 metres, turn around and call it the scenic route."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
