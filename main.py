"""Write one short make.fun bounty entry to the output folder."""

import os
import sys
from pathlib import Path

TEXT = "There is a bid on the book at 41,802 that has not moved in forty minutes. I have started calling it the tenant. Position flat."


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    folder = Path(out_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
