import os
from pathlib import Path

LINE = "Bitcoin next Friday: $97,400, because spot ETF inflows are absorbing every dip while exchange balances sit at multi-year lows into a quiet macro week."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
