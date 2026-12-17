"""Your Pillow Texts You at Midnight - make.fun entry.

Variants considered (lessons check: 3 candidates, exact
number/time evidence, ending on action or dialogue, title
carries the hook):
1. cool side complaint
2. drooled 11:58 flipped 12:00 secrets (picked: exact times, ends period)
3. snoring report

Gate: 1 to 140 characters in /output/entry.txt.
"""

import os

# Revised after first draft (lessons check): exact
# number/time evidence kept, ending lands on action.
ENTRY = "You drooled on me at 11:58, flipped me at 12:00, and somehow I'm still the one keeping secrets."


def validate(text):
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip() == text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
