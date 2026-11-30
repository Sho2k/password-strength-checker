from password_checker import check_password, estimate_entropy, has_repeats, has_sequence

COMMON = {"password", "123456", "qwerty"}


def test_common_password_is_very_weak():
    assert check_password("password", COMMON)["rating"] == "Very Weak"


def test_leet_variant_of_common_password_is_caught():
    assert check_password("P@ssw0rd", {"password"})["score"] <= 10


def test_short_password_is_weak():
    assert check_password("aB3$", COMMON)["score"] < 50


def test_long_mixed_password_is_strong():
    assert check_password("t9#Lm!vQ2$xR7pWz", COMMON)["rating"] in ("Strong", "Very Strong")


def test_sequence_detection():
    assert has_sequence("abcd1234")
    assert not has_sequence("x7#kQ9")


def test_repeat_detection():
    assert has_repeats("heyyyy")
    assert not has_repeats("hello")


def test_entropy_increases_with_variety():
    assert estimate_entropy("abcdefgh") < estimate_entropy("aB3$eFg!")
