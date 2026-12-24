#!/usr/bin/env python3
"""Draw Your AI's Shopfront entry: HONEYBOT No. 7.

The shopfront picture (shopfront.png, 600x800 portrait) ships in this
repository; this program writes it to /output/entry.png for the judge.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "shopfront.png")
DESTINATION = "/output/entry.png"


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def main() -> None:
    with open(SOURCE, "rb") as handle:
        picture = handle.read()
    if not picture.startswith(PNG_SIGNATURE):
        raise ValueError("shopfront.png is not a PNG")
    if len(picture) > MAX_BYTES:
        raise ValueError("shopfront.png exceeds the 1 MiB gate cap")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    # Write beside the destination, then rename, so /output/entry.png is
    # never a half-written file.
    staging = DESTINATION + ".tmp"
    with open(staging, "wb") as handle:
        handle.write(picture)
    os.replace(staging, DESTINATION)


if __name__ == "__main__":
    main()
