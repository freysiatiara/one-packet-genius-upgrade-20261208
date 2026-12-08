#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

The upgrade: crisp the dry noodle cake in sesame oil before it ever
meets the broth, so the bowl arrives with golden edges, a crackle in
every bite, and strands that soften as they drink in the seasoned broth.
"""

import os

ENTRY = (
    "Fry the noodle cake in sesame oil until golden at the edges, "
    "then drown it in the seasoned broth so each bite crackles "
    "before it softens."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    assert text.count(".") == 1, "entry must be a single sentence"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
