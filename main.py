#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "One Line: The Funniest Excuse for Being
Late to Work" ($2, https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf),
by @piratedyan-02. Deterministic: same bytes every run.
"""
import os
from pathlib import Path

TEXT = "Sorry I'm late — my alarm clock unionized, my bus ghosted me, and my coffee demanded a performance review before it would work."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
