"""Write the make.fun bounty entry text to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "At 6:04 on Friday the deploy finished and 12,000 shopping carts briefly forgot what they were holding. Nobody screamed. The carts stood."


def output_directory() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_directory())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
