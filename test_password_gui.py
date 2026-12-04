import pytest

pytest.importorskip("tkinter")  # skip if Tkinter isn't installed

from password_checker import check_password  # noqa: E402
from password_gui import RATING_COLORS, bar_value, style_name  # noqa: E402


def test_every_rating_has_a_color():
    for pw in ["password", "abc12345", "Summer2024", "t9#Lm!vQ2$xR7pWz"]:
        assert check_password(pw)["rating"] in RATING_COLORS


def test_bar_value_is_clamped():
    assert bar_value(-5) == 0
    assert bar_value(50) == 50
    assert bar_value(140) == 100


def test_style_name_has_no_spaces():
    assert " " not in style_name("Very Strong")
