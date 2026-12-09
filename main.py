#!/usr/bin/env python3
"""Write the one-line SOL price call to /output/entry.txt.

Pure standard library. The entry is a single sentence: an exact SOL/USD
price call for tomorrow plus the single catalyst behind it.
"""

from pathlib import Path

ENTRY = (
    "SOL closes tomorrow at $66.40 as perp shorts stacked above today's "
    "$63.27 high are forced to buy back through $64, turning stops into demand."
)


def write_entry() -> Path:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 characters, got {len(text)}"
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(text + "\n", encoding="utf-8")
        return out_path
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(text + "\n", encoding="utf-8")
        return out_path


if __name__ == "__main__":
    path = write_entry()
    print(f"wrote {len(ENTRY)} chars to {path}")
