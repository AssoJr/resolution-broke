#!/usr/bin/env python3
"""The Resolution I Already Broke: one line entry."""
from pathlib import Path
LINE = "Resolution: save money in 2027. Broke it Jan 1: a $38 leather planner to write 'save money' in nicer handwriting."
def main() -> None:
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LINE)
if __name__ == "__main__":
    main()
