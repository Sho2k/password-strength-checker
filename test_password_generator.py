import string

import pytest

from password_generator import generate_password


def test_length_is_correct():
    assert len(generate_password(20)) == 20


def test_contains_all_selected_types():
    for _ in range(50):
        pw = generate_password(12)
        assert any(c in string.ascii_lowercase for c in pw)
        assert any(c in string.ascii_uppercase for c in pw)
        assert any(c in string.digits for c in pw)
        assert any(c in string.punctuation for c in pw)


def test_no_symbols_option():
    for _ in range(50):
        assert not any(c in string.punctuation for c in generate_password(16, symbols=False))


def test_passwords_are_different():
    assert generate_password() != generate_password()


def test_invalid_length_raises():
    with pytest.raises(ValueError):
        generate_password(4)
