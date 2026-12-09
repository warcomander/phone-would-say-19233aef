#!/usr/bin/env python3
"""Best Friend, Face-First.

The funniest thing your phone would say, in the phone's own voice, in one line.
The voice is the phone's own: loyal, a little bruised, and still joking.
Writes the line to entry.txt (and prints it) deterministically.
"""

import argparse
import os
import sys
from pathlib import Path

LINE = "He calls me his best friend, then drops me face-first on concrete just to see if I still love him."


def resolve_out_dir(out_dir):
    if out_dir:
        return Path(out_dir)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the phone's one line to entry.txt."
    )
    parser.add_argument(
        "--out-dir", default=None, help="Directory to write entry.txt into."
    )
    args = parser.parse_args(argv)
    out_dir = resolve_out_dir(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
