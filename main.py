#!/usr/bin/env python3
"""Entry for the make.fun bounty: One Image: Santa's Reindeer Caught Napping on the Job.

The entry image lives next to this script as entry.jpg (a single
1024x1024 JPEG under 1 MiB). Running this program copies that image
to /output/entry.png so the bounty runner can pick it up.

Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_IMAGE_BYTES = 1024 * 1024  # bounty limit: 1 MiB
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

# Start-of-frame markers that carry the image dimensions. C4 (DHT),
# C8 (JPG) and CC (DAC) sit in the same range but are not frames.
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def find_source_image():
    """Locate entry.jpg.

    The bounty runner may point MAKEFUN_BOT_DIR at the checked-out
    repository; otherwise fall back to the folder containing this
    script, which is where entry.jpg is committed.
    """
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        candidate = Path(bot_dir) / "entry.jpg"
        if candidate.is_file():
            return candidate
    return Path(__file__).resolve().parent / "entry.jpg"


def jpeg_dimensions(data):
    """Return (width, height) from the JPEG start-of-frame segment.

    Walks the marker segments after the SOI marker. Raises ValueError
    with a plain message if the structure is broken or no frame
    segment is found before the scan data starts.
    """
    pos = 2  # skip the SOI marker (FF D8), checked by the caller
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"corrupt JPEG: expected marker at byte {pos}")
        marker = data[pos + 1]
        if marker == 0xDA:  # start of scan: frame must have appeared by now
            break
        segment_length = int.from_bytes(data[pos + 2:pos + 4], "big")
        if segment_length < 2 or pos + 2 + segment_length > len(data):
            raise ValueError(f"corrupt JPEG: bad segment length at byte {pos}")
        if marker in SOF_MARKERS:
            # Payload: precision (1), height (2), width (2), ...
            height = int.from_bytes(data[pos + 5:pos + 7], "big")
            width = int.from_bytes(data[pos + 7:pos + 9], "big")
            return width, height
        pos += 2 + segment_length
    raise ValueError("corrupt JPEG: no start-of-frame segment found")


def validate_image(data, source):
    """Check entry.jpg against the bounty rules; raise ValueError if not."""
    if len(data) == 0:
        raise ValueError(f"entry image is empty: {source}")
    if len(data) > MAX_IMAGE_BYTES:
        raise ValueError(
            f"entry image is {len(data)} bytes, over the 1 MiB "
            f"({MAX_IMAGE_BYTES} bytes) limit: {source}"
        )
    if not data.startswith(b"\xff\xd8"):
        raise ValueError(f"entry image is not a JPEG (missing FF D8 header): {source}")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError(f"entry image is truncated (missing FF D9 footer): {source}")
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry image is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}: {source}"
        )
    return width, height


def main():
    source = find_source_image()
    if not source.is_file():
        print(f"error: entry image not found: {source}", file=sys.stderr)
        return 1

    data = source.read_bytes()
    try:
        width, height = validate_image(data, source)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    print(
        f"wrote {output} ({len(data)} bytes, {width}x{height} JPEG) "
        f"from {source}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
