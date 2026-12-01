"""Passphrase generator.

A passphrase is several random words joined together, e.g. "ocean-tulip-rocket-amber-pebble".
Passphrases are long, easy to remember, and strong when the words are truly random.

Usage:
    python passphrase_generator.py                  # 5 words
    python passphrase_generator.py -w 6 --number    # 6 words + a number
    python passphrase_generator.py -s " " --capitalize
"""

import argparse
import math
import secrets
from pathlib import Path

WORDLIST_FILE = Path(__file__).with_name("wordlist.txt")


def load_words(path: Path = WORDLIST_FILE) -> list[str]:
    """Load words from a text file (one per line). Raises FileNotFoundError if missing."""
    words = [line.strip().lower() for line in path.read_text().splitlines() if line.strip()]
    if len(words) < 100:
        raise ValueError("Word list is too small to be secure (need at least 100 words).")
    return words


def passphrase_entropy(num_words: int, wordlist_size: int, with_number: bool = False) -> float:
    """Entropy in bits: each random word adds log2(list size) bits; a 2-digit number adds ~6.6."""
    bits = num_words * math.log2(wordlist_size)
    if with_number:
        bits += math.log2(100)
    return round(bits, 1)


def generate_passphrase(num_words: int = 5, separator: str = "-", capitalize: bool = False,
                        with_number: bool = False, words: list[str] | None = None) -> str:
    """Return a random passphrase made of `num_words` words chosen with `secrets`."""
    if not 3 <= num_words <= 12:
        raise ValueError("Number of words must be between 3 and 12.")
    words = load_words() if words is None else words
    chosen = [secrets.choice(words) for _ in range(num_words)]
    if capitalize:
        chosen = [w.capitalize() for w in chosen]
    if with_number:
        chosen.append(str(secrets.randbelow(100)))
    return separator.join(chosen)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate random passphrases.")
    parser.add_argument("-w", "--words", type=int, default=5, help="number of words (default 5)")
    parser.add_argument("-n", "--count", type=int, default=1, help="how many passphrases (default 1)")
    parser.add_argument("-s", "--separator", default="-", help="separator between words (default '-')")
    parser.add_argument("--capitalize", action="store_true", help="capitalize each word")
    parser.add_argument("--number", action="store_true", help="add a random number at the end")
    args = parser.parse_args()

    try:
        words = load_words()
        for _ in range(args.count):
            print(generate_passphrase(args.words, args.separator, args.capitalize, args.number, words))
        bits = passphrase_entropy(args.words, len(words), args.number)
        print(f"\nEstimated strength: ~{bits} bits (word list size: {len(words)})")
    except (ValueError, FileNotFoundError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
