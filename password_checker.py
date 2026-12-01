"""Password Strength Checker.

Scores a password from 0-100, estimates entropy, and gives feedback.
The password is never printed, stored, or sent anywhere.

Usage:
    python password_checker.py            # prompts securely (hidden input)
"""

import math
import re
import string
from getpass import getpass
from pathlib import Path

COMMON_FILE = Path(__file__).with_name("common_passwords.txt")
SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop", "asdfghjkl", "zxcvbnm"]
LEET = str.maketrans("@4301$5!7", "aaeoissit"[:9])


def load_common_passwords(path: Path = COMMON_FILE) -> set[str]:
    """Load a set of common passwords (lowercase). Returns empty set if missing."""
    try:
        return {line.strip().lower() for line in path.read_text().splitlines() if line.strip()}
    except FileNotFoundError:
        return set()


def estimate_entropy(password: str) -> float:
    """Rough entropy in bits: length * log2(size of character pool used)."""
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"\d", password):
        pool += 10
    if re.search(r"[^A-Za-z0-9]", password):
        pool += len(string.punctuation)
    return round(len(password) * math.log2(pool), 1) if pool else 0.0


def has_sequence(password: str, length: int = 4) -> bool:
    """True if the password contains a run like 'abcd', '1234' or 'qwer' (also reversed)."""
    lowered = password.lower()
    for seq in SEQUENCES:
        for s in (seq, seq[::-1]):
            for i in range(len(s) - length + 1):
                if s[i:i + length] in lowered:
                    return True
    return False


def has_repeats(password: str, length: int = 3) -> bool:
    """True if one character repeats `length`+ times in a row (e.g. 'aaa')."""
    return re.search(r"(.)\1{%d,}" % (length - 1), password) is not None


def check_password(password: str, common: set[str] | None = None) -> dict:
    """Analyse a password and return score, rating, entropy and feedback."""
    common = load_common_passwords() if common is None else common
    score = 0
    feedback = []

    # Length
    n = len(password)
    if n >= 16:
        score += 40
    elif n >= 12:
        score += 30
    elif n >= 8:
        score += 15
    else:
        feedback.append("Use at least 12 characters (16+ is better).")
    if 8 <= n < 12:
        feedback.append("Longer is stronger: aim for 12+ characters.")

    # Character variety
    checks = [
        (r"[a-z]", "lowercase letters"),
        (r"[A-Z]", "uppercase letters"),
        (r"\d", "numbers"),
        (r"[^A-Za-z0-9]", "symbols"),
    ]
    for pattern, label in checks:
        if re.search(pattern, password):
            score += 10
        else:
            feedback.append(f"Add {label}.")

    # Weakness penalties
    lowered = password.lower()
    normalized = lowered.translate(LEET)
    if lowered in common or normalized in common:
        score = min(score, 10)
        feedback.append("This is a very common password. Avoid it.")
    if has_sequence(password):
        score -= 15
        feedback.append("Avoid sequences like 'abcd', '1234' or 'qwer'.")
    if has_repeats(password):
        score -= 10
        feedback.append("Avoid repeating the same character (e.g. 'aaa').")
    if n and len(set(password)) / n < 0.5:
        score -= 10
        feedback.append("Too many repeated characters; use more variety.")

    # Bonus for high entropy
    entropy = estimate_entropy(password)
    if entropy >= 80:
        score += 20

    score = max(0, min(100, score))
    if score < 30:
        rating = "Very Weak"
    elif score < 50:
        rating = "Weak"
    elif score < 70:
        rating = "Fair"
    elif score < 90:
        rating = "Strong"
    else:
        rating = "Very Strong"

    if not feedback:
        feedback.append("Looks great. Use a unique password for every account.")

    return {"score": score, "rating": rating, "entropy_bits": entropy, "feedback": feedback}


def main() -> None:
    print("=== Password Strength Checker ===")
    print("(Your input is hidden and is never stored.)\n")
    password = getpass("Enter a password to test: ")
    if not password:
        print("No password entered.")
        return
    result = check_password(password)
    print(f"\nScore   : {result['score']}/100")
    print(f"Rating  : {result['rating']}")
    print(f"Entropy : ~{result['entropy_bits']} bits")
    print("Tips:")
    for tip in result["feedback"]:
        print(f"  - {tip}")

    # Suggest an easy-to-remember passphrase when the password is weak
    if result["score"] < 50:
        from passphrase_generator import generate_passphrase

        print("\nTry a passphrase instead (long, random and easy to remember):")
        print(f"  {generate_passphrase(5)}")


if __name__ == "__main__":
    main()
