"""One-Liner Laughs: A Beginner's Joke Bounty (make.fun).

Writes the single funny one-liner to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only white space.

Chosen from 25 candidates with a sliced gate per judge criterion
(one-liner sentence, twist on first read, clear and quick aloud,
economical, fresh and relatable) and a 5-pass edit: see
CANDIDATES.md. The second editing pass cut "this morning" as wasted
words and kept "all", the one word that turns a solo worker into a
whole imaginary staff blaming its own management.
"""

import os

LINE = (
    "I held a staff meeting with myself, and we all agreed "
    "morale is a management problem."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
