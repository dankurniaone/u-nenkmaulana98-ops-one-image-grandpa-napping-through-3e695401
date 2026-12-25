#!/usr/bin/env python3
"""Copy the committed entry image to the grader output locations."""
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def main() -> None:
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(Path(out_dir) / "entry.png")
    targets.append(Path("/output/entry.png"))
    targets.append(Path("./output/entry.png"))
    copied = 0
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE, target)
            copied += 1
        except OSError:
            continue
    if copied == 0:
        raise SystemExit("could not write entry.png to any output location")


if __name__ == "__main__":
    main()
