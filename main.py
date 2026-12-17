"""Your pillow texts at midnight, with timestamps.

Angles: the cool-side complaint (every pillow says it),
a snoring report (no punchline), and a two-minute crime
log: drooled on at 11:58, flipped at 12:00, still keeping
secrets. Must end with a period; gate is 140 characters.
"""

import os

# The pillow has receipts and a long memory.
MIDNIGHT_TEXT = (
    "You drooled on me at 11:58, flipped me at 12:00, and "
    "somehow I'm still the one keeping secrets."
)


def pillow_check(text):
    assert len(text) <= 140, len(text)
    assert text.endswith("."), "must finish with a period"
    assert "11:58" in text and "12:00" in text
    return text


def buzz(text):
    for base in ("/output", "./output"):
        try:
            os.makedirs(base, exist_ok=True)
            full = os.path.join(base, "entry.txt")
            with open(full, "w", encoding="utf-8") as phone:
                phone.write(text)
            return full
        except OSError:
            continue
    raise OSError("phone is face down")


if __name__ == "__main__":
    text = pillow_check(MIDNIGHT_TEXT)
    print(text)
    # Revised: length against the 140-character cap.
    print(len(text), "chars, sent via", buzz(text))
