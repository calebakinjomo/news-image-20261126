"""Entry program for make.fun bounty news-image-20261126.

Copies the committed front-page image (entry.png) to the output
directory as entry.png. Deterministic: no timestamps, no randomness,
no network; the output bytes are exactly the committed image bytes.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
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
