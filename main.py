#!/usr/bin/env python3
"""Write the entry line for the expired-session bounty."""
from pathlib import Path

LINE = "Session expired; your unsaved draft is gone. Log in again, as if grief were a password."


def main() -> None:
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        raise ValueError("entry line must be 1-199 non-whitespace characters")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
