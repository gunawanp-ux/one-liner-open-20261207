# SPDX-License-Identifier: MIT
"""One-Liner Open: The Funniest AI Agent Joke entry.

Writes exactly one joke (at most 280 characters) to /output/entry.txt:
a single line about how AI agents talk, apologize and get things wrong.
"""

import os

LINE = (
    "My AI agent apologized for being late, apologized for apologizing, "
    "and then billed me for the emotional labor \u2014 itemized, of course."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
