"""Entry program for make.fun bounty news-image-20261126.

Copies the committed front-page image (entry.png) to the output
directory as entry.png. The source is checked to be a real PNG before
copying, so a corrupted or swapped file fails fast instead of shipping
a broken entry. Deterministic: no timestamps, no randomness, no
network; the output bytes are exactly the committed image bytes.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    # Validate the source is a real PNG before copying: the entry must
    # be the committed image, not a truncated or mislabelled file.
    with open(source, "rb") as f:
        if f.read(len(PNG_MAGIC)) != PNG_MAGIC:
            raise RuntimeError("source entry.png is not a valid PNG")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)
    # Guard against a truncated copy: the output must be the whole image.
    if os.path.getsize(destination) != os.path.getsize(source):
        raise RuntimeError("copied entry.png is incomplete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
