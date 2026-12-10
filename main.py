"""The Funniest One-Line Excuse for Being Late - make.fun entry.

Writes a single line - the funniest excuse for being late - to
entry.txt in MAKEFUN_OUTPUT_DIR (fallback /output). Deterministic,
stdlib only, no network, no clock, no local imports.
"""

import os

ENTRY = (
    "Sorry \u2014 I got stuck behind a hearse and it felt rude to overtake."
)


def main():
    line = ENTRY
    if not line or line != line.strip():
        raise SystemExit("entry must be non-blank with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise SystemExit("entry must not contain control characters")
    if not 1 <= len(line) <= 120:
        raise SystemExit("entry must be 1-120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise SystemExit("written entry.txt does not match the gated line")


if __name__ == "__main__":
    main()
