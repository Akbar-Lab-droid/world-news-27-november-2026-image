#!/usr/bin/env python3
"""Copy the committed broadsheet image to the grader's output folder.

Standard library only: the grading sandbox has no third-party packages
and no network, so this program only copies a file that ships in the
repository. Running it twice writes the same bytes every time.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUTPUT_DIR / "entry.png")


if __name__ == "__main__":
    main()
