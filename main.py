#!/usr/bin/env python3
"""Publish the finished front page image to the output directory."""

import os
import shutil
from pathlib import Path

# The artwork ships beside this script, so publishing is a plain copy.


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
