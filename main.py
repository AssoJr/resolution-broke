"""One-liner entry: The Resolution I Already Broke.

Prints the entry line and, when the output directory is writable,
also saves it to /output/entry.txt for the bounty grader.
"""

LINE = (
    "Resolution: save money in 2027. Broke it Jan 1: a $38 leather "
    "planner to write 'save money' in nicer handwriting."
)

# Brief limit: the one-liner must fit within 160 characters.
assert len(LINE) <= 160, "entry must be at most 160 characters"


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
