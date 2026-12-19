#!/usr/bin/env python3
"""LateAgain — write the entry text to /output/entry.txt.

No dependencies. Falls back to ./output/entry.txt when /output is not
writable (local testing).
"""

import os

ENTRY = (
    "LateAgain turns a panicked morning into a boss-ready excuse in one tap "
    "— like: 'My alarm clock filed for divorce and took the snooze button "
    "in the settlement.' Pick your disaster (traffic, cat, coffee, cosmic "
    "bad luck), set believability from honest to heroic, and get a fresh "
    "one-liner plus a polite follow-up to copy to your manager. Save "
    "favorites and never reuse the train story twice. Download LateAgain "
    "and be unforgettably late."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, f"entry length {len(ENTRY)} out of gate"
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(f"wrote {path} ({len(ENTRY)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
