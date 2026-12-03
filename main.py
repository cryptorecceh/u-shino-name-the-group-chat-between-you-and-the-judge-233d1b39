"""Name the Group Chat Between You and the Judge AI.

Writes exactly one funny group chat name (max 140 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set.
Pure Python standard library, deterministic: the same name on every run,
no input, no network, no randomness, no clock.
"""

import os
import sys

NAME = "I brought snacks for my own sentencing"

MAX_CHARS = 140


def problems(name):
    """Return a list of gate problems with `name`, or [] when it is valid."""
    found = []
    if name == "":
        found.append("empty")
    if name != name.strip():
        found.append("leading or trailing whitespace")
    if name.strip() == "":
        found.append("only whitespace")
    if len(name) > MAX_CHARS:
        found.append("over 140 characters")
    if "\n" in name or "\r" in name:
        found.append("contains a line break")
    return found


def main(argv):
    """Entry point: --check validates without writing, else writes the name."""
    if "--check" in argv:
        bad = problems(NAME)
        if bad:
            print("CHECK FAILED: " + "; ".join(bad), file=sys.stderr)
            return 1
        print("CHECK OK: %d characters" % len(NAME))
        print(NAME)
        return 0
    bad = problems(NAME)
    if bad:
        print("refusing to write invalid name: " + "; ".join(bad), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("cannot create output directory %s: %s" % (out_dir, exc), file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NAME + "\n")
    # Read back and confirm the file holds exactly the validated name.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != NAME + "\n":
        print("read-back mismatch in " + path, file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(NAME)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
