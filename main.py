"""Write entry.txt to the output directory after checking the gate.

Gate: entry.txt is UTF-8 text of 1 to 160 characters and not only
whitespace. Python 3 standard library only; no network access.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 160


def die(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def check_gate(text):
    if len(text) < 1 or len(text) > MAX_CHARS:
        die("entry has %d characters, gate allows 1..%d" % (len(text), MAX_CHARS))
    if text.strip() == "":
        die("entry is only whitespace")


def load_entry():
    path = Path(__file__).resolve().parent / "entry.txt"
    try:
        raw = path.read_bytes()
    except OSError as exc:
        die("cannot read entry.txt: %s" % exc)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        die("entry.txt is not valid UTF-8: %s" % exc)
    check_gate(text)
    return raw


def main():
    raw = load_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_bytes(raw)
    written = dest.read_bytes()
    if written != raw:
        die("written output does not match entry.txt")
    check_gate(written.decode("utf-8"))


if __name__ == "__main__":
    main()
