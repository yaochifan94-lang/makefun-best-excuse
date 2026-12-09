"""Best Excuse Wins — entry program.

Writes one single-sentence excuse for missing a deadline to
/output/entry.txt (gate: UTF-8 text, 1-140 characters).
"""

import os

LINE = (
    "Sorry it's late — I finished it on Tuesday, showed it to one person, "
    "and that person showed it to Legal."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
