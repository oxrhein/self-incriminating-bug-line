"""Self-incriminating bug-report subject line entry for make.fun.

Writes one funny subject line (at most 200 characters) to entry.txt
inside the output directory named by MAKEFUN_OUTPUT_DIR (default
/output). The reporter is unmistakably the one at fault: the password
was written down, photographed, and posted for everyone to see,
so the app is the only party behaving sensibly here.
"""

import os

LINE = (
    "Bug: app rejects the password I wrote on a sticky note, "
    "photographed, and posted in #general"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not match the bug line"
    assert 1 <= len(written) <= 200, "line must be 1-200 characters"
    print(LINE)


if __name__ == "__main__":
    main()
