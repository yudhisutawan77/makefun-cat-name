"""make.fun entry: Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text -- the cat's name and the reason behind it --
to the grader's output file. Output resolution order:
  1. $ENTRY_OUT (file, or a directory -> entry.txt inside it)
  2. $MAKEFUN_OUTPUT_DIR (directory -> entry.txt inside it)
  3. /output/entry.txt
  4. ./entry.txt (last resort only)
"""

import os
import sys

ENTRY_TEXT = (
    "Ojek, because he turned up at our gate at 2 a.m., "
    "meowed like a fare was due, "
    "and has been collecting chicken as payment ever since."
)


def _entry_out_target():
    """Return the output file path, or None if ENTRY_OUT is unset."""
    raw = os.environ.get("ENTRY_OUT", "").strip()
    if not raw:
        return None
    if os.path.isdir(raw):
        return os.path.join(raw, "entry.txt")
    return raw


def _makefun_dir_target():
    """Return entry.txt inside $MAKEFUN_OUTPUT_DIR, or None if unset."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw:
        return None
    return os.path.join(raw, "entry.txt")


def resolve_output_path():
    """Pick the output file using the resolver chain above."""
    for candidate in (
        _entry_out_target(),
        _makefun_dir_target(),
    ):
        if candidate:
            return candidate
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(path):
    """Write the entry text byte-identically (single line, trailing newline)."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    return path


def main(argv=None):
    target = resolve_output_path()
    try:
        written = write_entry(target)
    except OSError:
        written = write_entry(os.path.join(os.getcwd(), "entry.txt"))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
