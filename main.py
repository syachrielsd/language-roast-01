#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes a single-line roast of Java to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no network, no file reads.

The line: Java 21 ships pattern matching, yet a 2014 enterprise app is
still stuck on Java 8 because the one ops guy who knew how to upgrade
it retired in 2022 -- and Gary was the upgrade plan. Four escalating
beats, five concrete specifics (21, 2014, 8, Gary, 2022), human stakes
in the final clause, which reframes the whole line.
"""

import os

LINE = (
    "Java 21 gave me pattern matching and my 2014 enterprise app "
    "still runs Java 8 because Gary in ops retired in 2022 \u2014 "
    "and Gary was the upgrade plan."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
