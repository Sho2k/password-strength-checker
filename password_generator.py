"""Secure password generator.

Uses the `secrets` module (cryptographically secure), not `random`.

Usage:
    python password_generator.py                 # 16-character password
    python password_generator.py -l 20 --no-symbols
    python password_generator.py -n 5 --check    # 5 passwords, each rated
"""

import argparse
import secrets
import string

from password_checker import check_password

MIN_LENGTH = 8
MAX_LENGTH = 128


def generate_password(length: int = 16, upper: bool = True, digits: bool = True,
                      symbols: bool = True) -> str:
    """Return a random password containing at least one of each selected type."""
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(f"Length must be between {MIN_LENGTH} and {MAX_LENGTH}.")

    pools = [string.ascii_lowercase]
    if upper:
        pools.append(string.ascii_uppercase)
    if digits:
        pools.append(string.digits)
    if symbols:
        pools.append(string.punctuation)

    # Guarantee one character from every selected pool
    chars = [secrets.choice(pool) for pool in pools]

    # Fill the rest from all pools combined
    all_chars = "".join(pools)
    chars += [secrets.choice(all_chars) for _ in range(length - len(chars))]

    # Shuffle securely so the guaranteed characters aren't always first
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate strong random passwords.")
    parser.add_argument("-l", "--length", type=int, default=16, help="password length (default 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="how many passwords (default 1)")
    parser.add_argument("--no-upper", action="store_true", help="exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="exclude symbols")
    parser.add_argument("--check", action="store_true", help="show strength rating for each")
    args = parser.parse_args()

    try:
        for _ in range(args.count):
            pw = generate_password(args.length, not args.no_upper,
                                   not args.no_digits, not args.no_symbols)
            if args.check:
                result = check_password(pw)
                print(f"{pw}   [{result['rating']}, {result['score']}/100]")
            else:
                print(pw)
    except ValueError as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
