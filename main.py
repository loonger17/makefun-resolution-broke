"""Write the make.fun entry to the configured output directory."""

from pathlib import Path
import os

MAKEFUN_ENTRY = "I vowed to cook dinner nightly, but on the very first evening I burned a frozen pizza so badly the smoke alarm ordered takeout."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MAKEFUN_ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
