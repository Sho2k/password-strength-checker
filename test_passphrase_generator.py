import pytest

from passphrase_generator import generate_passphrase, load_words, passphrase_entropy

WORDS = ["apple", "river", "cloud", "tiger", "maple", "ocean", "stone", "flame"] * 20


def test_word_count():
    assert len(generate_passphrase(5, words=WORDS).split("-")) == 5


def test_custom_separator():
    assert " " in generate_passphrase(4, separator=" ", words=WORDS)


def test_capitalize():
    for w in generate_passphrase(4, capitalize=True, words=WORDS).split("-"):
        assert w[0].isupper()


def test_number_added():
    assert generate_passphrase(4, with_number=True, words=WORDS).split("-")[-1].isdigit()


def test_invalid_word_count():
    with pytest.raises(ValueError):
        generate_passphrase(1, words=WORDS)


def test_entropy_grows_with_words():
    assert passphrase_entropy(6, 300) > passphrase_entropy(4, 300)


def test_wordlist_loads_and_has_no_duplicates():
    words = load_words()
    assert len(words) == len(set(words))
