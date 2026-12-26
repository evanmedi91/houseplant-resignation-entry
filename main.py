"""I Did Not Die, I Resigned - one sentence for make.fun."""

import os
from pathlib import Path

LINE = (
    "I didn't die while you were on holiday; I resigned after two weeks "
    "of being watered with your neighbour's optimism and one thimble."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
