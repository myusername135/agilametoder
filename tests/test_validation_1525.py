from fractions import Fraction
import pytest

from silverguiden.validation_1525 import (
    validate_amount,
    validate_coin_name,
    validate_conversion_input,
)


@pytest.mark.parametrize("namn, forvantat", [
    ("mark", "mark"),
    ("  Mark  ", "mark"),
    ("ÖRTUG", "örtug"),
    ("daler", "daler"),
    ("Skilling", "skilling"),
])
def test_validate_coin_name_ok(namn, forvantat):
    assert validate_coin_name(namn) == forvantat


@pytest.mark.parametrize("ogiltigt_namn", ["", "   ", "okänd", 123, None])
def test_validate_coin_name_fel(ogiltigt_namn):
    with pytest.raises(ValueError):
        validate_coin_name(ogiltigt_namn)


@pytest.mark.parametrize("antal", [0, 1, 5, 768])
def test_validate_amount_ok(antal):
    assert validate_amount(antal) == antal


def test_validate_amount_negativt():
    with pytest.raises(ValueError):
        validate_amount(-1)


@pytest.mark.parametrize("ogiltigt_antal", [True, False, 1.5, "2", Fraction(1, 2), None])
def test_validate_amount_fel_typ(ogiltigt_antal):
    with pytest.raises(TypeError):
        validate_amount(ogiltigt_antal)


def test_validate_conversion_input_ok():
    res = validate_conversion_input({"  Mark ": 2, "Öre": 3})
    assert res == {"mark": 2, "öre": 3}


@pytest.mark.parametrize("ogiltig_input", [{}, [], "mark", None, 10])
def test_validate_conversion_input_fel(ogiltig_input):
    with pytest.raises(ValueError):
        validate_conversion_input(ogiltig_input)

