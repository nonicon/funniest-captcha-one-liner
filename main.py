#!/usr/bin/env python3
"""Entry for the funniest CAPTCHA one-liner bounty.

The program writes a single joke line to /output/entry.txt: the funniest
remark a CAPTCHA could make to a human trying to prove they are not a
robot. The file contains only that line, written verbatim with no trailing
newline — 83 characters, comfortably within the 1-200 character limit.
Standard library only, with no network access.
"""

import os
import sys

# The entry: one line spoken by the CAPTCHA itself — polite, suspicious,
# faintly smug, and aimed squarely at the human reading it right now.
ENTRY = "Nothing personal \u2014 I just find it a little suspicious that you paused to read this."


def main() -> int:
    if len(ENTRY) < 1 or len(ENTRY) > 200 or not ENTRY.strip():
        print("entry fails the 1-200 character gate", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(target, 0o644)

    print(f"wrote {len(ENTRY)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
