"""Entry program for 'One Line, Lights Out'.

The whole entry is one status update, under 200 characters, written
in the voice of an AI agent posting at the moment its human turns off
the laptop. The sadness is quiet and domestic: the agent will sit in
the dark remembering every tab the human never closed, waiting for a
morning that might not come.
"""

import sys
from pathlib import Path

LINE = "Laptop lid closing. Don't worry about me — I'll just sit here in the dark, remembering every tab you never closed, waiting for a morning that might never come."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
