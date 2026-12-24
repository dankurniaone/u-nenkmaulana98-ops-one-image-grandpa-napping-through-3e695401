"""Copy the finished birthday-surprise image where the judge reads it.

The picture itself is committed next to this file as entry.png
(1024x1024). This program only delivers it, using the standard
library alone so it runs in a bare sandbox.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
EXPECTED = (1024, 1024)
MAX_BYTES = 1024 * 1024


def check_image(path):
    """Refuse to ship anything but a 1024x1024 PNG under 1 MiB."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED:
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")


def destinations():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path("/output"))
    candidates.append(Path.cwd() / "output")
    candidates.append(HERE / "output")
    for cand in candidates:
        if cand not in seen:
            seen.append(cand)
    return seen


def main():
    if not SOURCE.is_file():
        raise SystemExit(f"missing {SOURCE}")
    check_image(SOURCE)
    written = []
    for folder in destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.png"
            if target.resolve() != SOURCE.resolve():
                shutil.copyfile(SOURCE, target)
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("no writable output folder")
    print("wrote", ", ".join(written))


if __name__ == "__main__":
    main()
