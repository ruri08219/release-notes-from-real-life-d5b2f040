"""Release Notes From Real Life — make.fun bounty entry.

Writes one brutally honest changelog line (160 characters at most) for an
everyday habit to /output/entry.txt, where the house judge compares it
two at a time against the other entries.
"""

import os

ENTRY = (
    "v2.1.0 \u2014 Fixed: 'five more minutes' in bed now reports the "
    "actual 47; the snooze button has been removed for lying."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
