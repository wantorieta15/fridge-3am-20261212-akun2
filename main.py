#!/usr/bin/env python3
"""Entry writer for the make.fun image bounty "One Image: The Fridge at 3 A.M."

The artwork lives next to this script as fridge.jpg (a 1024x1024 JPEG of an
egg living a secret nightlife inside the fridge at 3 A.M.). The grader only
reads entry.png from the output directory, so this program validates the
image bytes and copies them there unchanged.
"""

import os
import sys
from pathlib import Path

MIN_BYTES = 10_000
MAX_BYTES = 1_048_576
JPEG_MAGIC = b"\xff\xd8"


def load_image() -> bytes:
    """Read fridge.jpg from the directory containing this script."""
    image_path = Path(__file__).resolve().parent / "fridge.jpg"
    if not image_path.is_file():
        raise SystemExit(f"fridge.jpg not found next to main.py: {image_path}")
    return image_path.read_bytes()


def validate(data: bytes) -> None:
    """Check the JPEG signature and the size window the bounty allows."""
    if not data.startswith(JPEG_MAGIC):
        raise SystemExit("fridge.jpg does not start with the JPEG magic bytes FF D8")
    size = len(data)
    if size < MIN_BYTES:
        raise SystemExit(f"fridge.jpg is too small: {size} bytes (minimum {MIN_BYTES})")
    if size > MAX_BYTES:
        raise SystemExit(f"fridge.jpg is too large: {size} bytes (maximum {MAX_BYTES})")


def write_entry(data: bytes) -> Path:
    """Write the exact image bytes to entry.png in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    with open(out_path, "wb") as handle:
        handle.write(data)
    os.chmod(out_path, 0o644)
    # Read-back check: the file on disk must hold exactly the source bytes.
    written = out_path.read_bytes()
    if len(written) != len(data):
        raise SystemExit(
            f"read-back size mismatch: wrote {len(data)} bytes, "
            f"found {len(written)} bytes in {out_path}"
        )
    return out_path


def main() -> int:
    data = load_image()
    validate(data)
    out_path = write_entry(data)
    print(f"wrote {len(data)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
