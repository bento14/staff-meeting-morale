"""One-Liner Laughs: A Beginner's Joke Bounty (make.fun), v2 upgrade.

Writes the single funny one-liner to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only white space.

V1 ("Staff Meeting With Myself") fell to 4329/5403 in round 2, so
v2 was chosen from 25 fresh candidates with a sliced gate per judge
criterion (one-liner sentence, twist on first read, clear and quick
aloud, economical, fresh and relatable) and a head-to-head against
v1: see CANDIDATES.md. The second editing pass kept "finally" (the
setup is a lifetime of not understanding), put the quoted excuse in
its own beat, and ended on "in my own kitchen", the words that make
the excuse fool nobody.
"""

import os

LINE = (
    "I finally understand my parents: I just told myself, "
    "\"We have food at home,\" in my own kitchen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
