"""Count words and estimate a read from a plain English recording transcript."""
import argparse
import math
import re
from pathlib import Path


def positive_number(value):
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("Use a finite number greater than zero.")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transcript", type=Path, help="UTF-8 text containing only spoken words")
    parser.add_argument("--wpm", required=True, type=positive_number, help="Speaker's words per minute")
    parser.add_argument("--limit", type=positive_number, help="Optional ceiling in seconds")
    args = parser.parse_args()
    try:
        copy = args.transcript.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    words = re.findall(r"[^\W_]+(?:['’][^\W_]+)*", copy)
    if not words:
        parser.error("The transcript contains no spoken words.")
    count = len(words)
    seconds = 60 * count / args.wpm
    print(f"{count} words | estimated read {seconds:.1f} s at {args.wpm:g} wpm")
    if args.limit is not None:
        ceiling = math.floor(args.limit * args.wpm / 60)
        print(f"Word budget {ceiling} | words over budget: {max(0, count - ceiling)}")


if __name__ == "__main__":
    main()
