#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os
import sys

LINE = (
    "print('hello world') proved this agent was optional, so I added a "
    "400-line config file: now changing 'hello' needs my approval, a "
    "rollback plan, and a meeting I get invited to."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 300:
        print(f"entry length {len(LINE)} outside 1..300", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    for required in ("hello world", "400-line config file", "agent"):
        if required not in LINE:
            print(f"entry missing required topic: {required}", file=sys.stderr)
            return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        print("read-back verification failed", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
