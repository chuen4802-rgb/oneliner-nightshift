"""Write the Nightshift tagline.

Running this program produces /output/entry.txt with one short tagline:
real agent payments, counted on-chain — and corrected in public when
we are wrong.
"""

import os

LINE = (
    "Real agent payments, counted on-chain — and corrected in public "
    "when we're wrong."
)


def main() -> None:
    text = LINE.strip() + "\n"
    words = text.split()
    if len(words) >= 15:
        raise ValueError(f"tagline must be under 15 words, got {len(words)}")
    if not 1 <= len(text.strip()) <= 100:
        raise ValueError("tagline must be 1-100 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(words)} words)")


if __name__ == "__main__":
    main()
