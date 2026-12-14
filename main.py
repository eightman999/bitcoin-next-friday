import os
from pathlib import Path

LINE = "Bitcoin next Friday: $94,250 - ETF inflows keep eating the order book while sellers run out of coins they actually want to sell."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
