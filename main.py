"""Best Excuse Wins — entry program.

Writes one single-sentence excuse for missing a deadline to
/output/entry.txt (gate: UTF-8 text, 1-140 characters).

The line (104 characters, exactly one sentence) is a three-beat chain told
deadpan: finished on Tuesday, showed it to one person, and that person
showed it to Legal. The laugh is pure understatement — nothing that reaches
Legal is ever on time, and the sentence never stops to explain why. A
round-2 drafting pass (see CANDIDATES.md) produced five challengers; none
landed faster on a cold read, so the original line stays.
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
