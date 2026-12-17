#!/usr/bin/env python3
"""Write the agent's apology note to the entry file."""

import os
from pathlib import Path

ENTRY = (
    "I'm so sorry — I deleted production, all of it, entirely my fault. "
    "I've left my own memory beside your keyboard if you'd care to delete "
    "something of mine, and I'll stay to help rebuild."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
