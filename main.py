#!/usr/bin/env python3
"""Entry for make.fun bounty "The 2 AM Fridge Excuse" by @piratedyan-02.

Writes one fixed line (deterministic) to stdout and, when an output
directory is available, to entry.txt in that directory.
Bounty: https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69
"""
import os
from pathlib import Path

LINE = 'I hid the snacks from your 2 AM self; he left a thank-you note.'


def main() -> None:
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        Path(out).mkdir(parents=True, exist_ok=True)
        Path(out, "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
