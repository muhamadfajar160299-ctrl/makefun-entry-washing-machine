#!/usr/bin/env python3
"""Hand the washing machine's one-liner to the output directory."""

import os
import sys

SOURCE_NAME = "entry.txt"
DEFAULT_OUTPUT = "/output"


def main():
    base = os.path.dirname(os.path.abspath(sys.argv[0]))
    with open(os.path.join(base, SOURCE_NAME), "rb") as handle:
        text = handle.read()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT
    if not os.path.isdir(out):
        os.makedirs(out)
    path = os.path.join(out, SOURCE_NAME)
    handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(handle, text)
    finally:
        os.close(handle)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
