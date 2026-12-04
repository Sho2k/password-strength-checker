# 🔐 Password Strength Checker

A command-line tool in Python that rates how strong a password is, estimates its entropy, and gives tips to improve it.

> **Privacy:** the password is typed with hidden input (`getpass`), and is never printed, saved, logged, or sent anywhere.

## Features
- Score from 0 to 100 with a rating (Very Weak → Very Strong)
- Entropy estimate in bits
- Checks length and character variety (lowercase, uppercase, numbers, symbols)
- Detects common passwords, including "leet" tricks like `P@ssw0rd`
- Detects sequences (`abcd`, `1234`, `qwer`) and repeated characters (`aaa`)
- Gives specific suggestions to improve

## Run it
```bash
python password_checker.py
```

Example:
```
=== Password Strength Checker ===
Enter a password to test:

Score   : 45/100
Rating  : Weak
Entropy : ~59.5 bits
Tips:
  - Longer is stronger: aim for 12+ characters.
  - Add symbols.
```

## Password Generator
Generate strong random passwords with Python's `secrets` module:
```bash
python password_generator.py                  # one 16-character password
python password_generator.py -l 20 -n 5       # five 20-character passwords
python password_generator.py --no-symbols     # letters and digits only
python password_generator.py --check          # show strength rating too
```

## Passphrase Generator
Random multi-word passphrases are long, easy to remember, and strong:
```bash
python passphrase_generator.py                    # 5 words, e.g. biscuit-walnut-prairie-ginger-needle
python passphrase_generator.py -w 6 --number      # 6 words plus a number
python passphrase_generator.py --capitalize -s " "
```
The checker also suggests a passphrase automatically when a password scores below 50.

**How strong is it?** Each random word adds `log2(word list size)` bits of entropy. The included list has 256 words (8 bits per word), so 5 words is about 40 bits. For real-world use, replace `wordlist.txt` with a larger list (for example the EFF long word list, 7,776 words, about 12.9 bits per word).

## Desktop App (GUI)
A Tkinter window with a live strength bar, show/hide toggle, tips, entropy, generators and a copy button:
```bash
python password_gui.py
```
Tkinter comes with Python on Windows and macOS. On Linux, install it with `sudo apt install python3-tk`.

## Run the tests
```bash
pip install -r requirements.txt
pytest
```

## How it works
| Check | Effect |
|-------|--------|
| Length (8 / 12 / 16+) | Up to +40 points |
| Each character type used | +10 points each |
| Entropy ≥ 80 bits | +20 bonus |
| Common password (or leet variant) | Score capped at 10 |
| Sequence / repeats / low variety | Penalties |

Entropy is estimated as `length × log2(character pool size)`. It's a rough guide, not a guarantee, because real attackers also use word lists and patterns.

## What I learned
- Regex for pattern detection
- Secure input handling with `getpass`
- Writing unit tests with pytest
- Why length matters more than complexity

## Ideas to extend
- Check against a larger breached-password list
- Clear the clipboard automatically after a few seconds

## License
MIT
