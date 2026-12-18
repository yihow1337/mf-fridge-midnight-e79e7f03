#!/usr/bin/env python3
"""Write the competition artifact to the output directory.

The entry is one sentence about opening the fridge at midnight, kept in
entry.txt so the joke stays separate from the program. The file is read
and written as raw UTF-8 bytes, so every run writes byte-for-byte the same
/output/entry.txt regardless of platform or locale.
"""
import os


def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as f:
        return f.read()


def main():
    data = load_entry()
    with open(resolve_output_path(), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
