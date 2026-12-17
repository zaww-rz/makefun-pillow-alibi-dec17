"""The Pillow's Alibi: One Funny Line (make.fun entry, final)."""

import os

ENTRY = (
    "Your Honor, I'm the pillow he punched flat for 3 years; "
    "at 7:04 he hit snooze a sixth time, so I hit back\u2014snooze."
)


def write_entry(target="/output/entry.txt"):
    """Write ENTRY plus a trailing newline, falling back to ./output."""
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        return target
    except OSError:
        fallback = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        return fallback


if __name__ == "__main__":
    print(write_entry())
