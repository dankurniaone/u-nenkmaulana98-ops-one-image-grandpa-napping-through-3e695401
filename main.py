#!/usr/bin/env python3
"""Copy entry.png to the output directory for grading.

Stdlib only, no network. Looks for the image next to this script first,
then in the current working directory. Writes to $MAKEFUN_OUTPUT_DIR
when set, and also tries /output and ./output when they are writable.
Exits non-zero only if the source is missing or no target is writable.
"""
import os
import shutil
import sys


def find_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "entry.png"),
                      os.path.join(os.getcwd(), "entry.png")):
        if os.path.isfile(candidate):
            return candidate
    return None


def main():
    src = find_entry()
    if src is None:
        print("entry.png not found", file=sys.stderr)
        return 1

    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])

    written = []
    seen = set()
    for target in targets:
        real = os.path.realpath(target)
        if real in seen:
            continue
        seen.add(real)
        try:
            os.makedirs(target, exist_ok=True)
            dest = os.path.join(target, "entry.png")
            if os.path.realpath(dest) != os.path.realpath(src):
                shutil.copyfile(src, dest)
            written.append(dest)
        except OSError:
            continue

    if not written:
        print("could not write entry.png to any output directory",
              file=sys.stderr)
        return 1
    for dest in written:
        print("wrote", dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
