"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line (157 characters) spoken by the fridge light: the concrete
leftover, the excuse mumbled mid-bite, who gets blamed at breakfast, and a
turn in the final clause.
"""

import os

LINE = (
    "I lit the dog's leftover birthday pupcake while he ate it, "
    "whispering, 'He can't read dates.' At breakfast he'll blame "
    "the dog — who sat beside me, watching."
)


def main() -> None:
    # The gate counts characters, so guard the exact limit before writing:
    # one line, no leading/trailing space, at most 160 characters.
    if not 1 <= len(LINE) <= 160 or LINE != LINE.strip() or "\n" in LINE:
        raise ValueError(f"line breaks the gate: {len(LINE)} characters")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
