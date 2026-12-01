#!/usr/bin/env python3
"""Release Notes From Real Life - writes one brutally honest changelog line."""
import os

LINE = (
    "v3.2.0: Fixed the 'one more episode' loop; autoplay now stops after "
    "4 episodes, 2:13 a.m., and a throat like sandpaper. (BUG-2041)"
)

def main():
    # Gate: 1-160 chars, not only whitespace; no trailing newline in the file.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
