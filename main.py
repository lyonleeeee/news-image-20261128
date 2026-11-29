#!/usr/bin/env python3
"""Entry program for the Saturday 28 November 2026 news-image entry.

The finished broadsheet is stored beside this file as entry.png.b64
(base64 text). This program only decodes that payload and writes it,
byte for byte, to entry.png inside the directory named by
MAKEFUN_OUTPUT_DIR. Standard library only, no network, no writes
outside the output directory, and it never changes the mode of the
output directory itself, so two runs produce identical bytes.
"""

import base64
import binascii
import os
import pathlib
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def load_image() -> bytes:
    here = pathlib.Path(__file__).resolve().parent
    encoded = (here / "entry.png.b64").read_text(encoding="ascii").strip()
    try:
        data = base64.b64decode(encoded, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise SystemExit(f"bad image payload: {exc}")
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("decoded payload is not a PNG")
    return data


def main() -> int:
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    data = load_image()
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as fh:
        fh.write(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
