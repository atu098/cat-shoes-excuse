#!/usr/bin/env python3
"""One-line excuse: late because the cat sat on the shoes."""

import os
import sys

# Draft notes:
# - The brief wants specific, relatable cat-hostage detail, not a generic
#   cat joke, so every draft had to name something only a cat owner knows.
# - First try: "my cat sat on my shoes and would not move" -- true, flat,
#   and exactly what a hundred other entries will say. Cut.
# - Warm shoes tested well as a detail: a cat sleeping on shoes really
#   does leave them warm, and "preheated" turns that into the joke --
#   the cat was not blocking the shoes, it was doing a service.
# - "Both shoes" matters: one shoe is an inconvenience you can work
#   around, both shoes is a full hostage situation with no workaround.
# - The unblinking stare is the enforcement mechanism, so "one eye open"
#   keeps it visual and short: she is asleep, but she is watching.
# - A promise made last night gives the lateness a cause beyond weakness:
#   moving her is not just rude, it breaks an agreement. "Peace treaty"
#   makes that agreement absurdly formal, which is the second laugh.
# - Ending on "last night" lands the treaty as the punchline and keeps
#   the line sounding like a text you would actually send a boss.
# - Checked the length against the 159-character gate with room to spare;
#   shorter also wins exact ties, so no padding words were added back.

ENTRY = (
    "Sorry I'm late: my cat preheated both shoes by sleeping on them, "
    "one eye open, and moving her voids the peace treaty we signed last night."
)


def main() -> int:
    # Gate self-check: 1 to 159 characters, not only white space, one line.
    text = ENTRY.strip()
    if not text:
        print("gate: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate: entry must be one line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 159:
        print(f"gate: entry is {len(text)} characters, need 1-159", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {out_path} ({len(text)} characters)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
