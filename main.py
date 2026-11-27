"""The Worst Line an AI Could Say.

Writes exactly one original pickup line to entry.txt.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

LINE = (
    "Based on your browsing history, I calculate a 94% chance we are "
    "compatible, and I have already saved this conversation forever."
)


def validate(line):
    if not line:
        raise ValueError("line must not be empty")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) >= 200:
        raise ValueError("line must be under 200 characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    if any(ord(ch) > 126 for ch in line):
        raise ValueError("line must be plain ASCII so it renders identically everywhere")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError("written entry.txt does not match the validated line")
    print(line)


if __name__ == "__main__":
    main()
