"""Entry: your pillow texts you at midnight.

At most 140 characters and ending with a period, written
to entry.txt in the output directory. The pillow objects
to being used as a lighthouse for late-night phone glow,
then adds a smaller complaint about the dreams.
"""
import os

# Revised after a length check: 122 characters, ends with a period.
TEXT = (
    "we need to talk about the 2 a.m. phone glow — I am a "
    "pillow, not a lighthouse, and your dreams keep asking "
    "for directions."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 140, len(TEXT)
    assert TEXT.endswith(".")
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
