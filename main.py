"""Funniest One-Line Programmer Horoscope.

Writes a single horoscope line for a programmer to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The line is fixed, deterministic, and self-contained: no randomness,
no clock, no network, no files read. Pure standard library.
"""

import os

# One line, 110 characters. Horoscope voice up front, the punch lands
# in the last few words: the Friday deploy you shipped pages you at
# 3am, by name.
LINE = (
    "This week, Saturn squares your Friday deploy: "
    "the feature you shipped at 4:59pm will page you at 3am, by name."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
