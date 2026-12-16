from fractions import Fraction
import pytest

from silverguiden.validation_1525 import (
    validate_amount,
    validate_coin_name,
    validate_conversion_input,
)

# Giltiga myntnamn godkänns och normaliseras (mellanslag och versaler)
@pytest.mark.parametrize("namn, forvantat", [
    ("mark", "mark"),
    ("  Mark  ", "mark"),
    ("ÖRTUG", "örtug"),
    ("daler", "daler"),
    ("Skilling", "skilling"),
])
def test_validate_coin_name_ok(namn, forvantat):
    assert validate_coin_name(namn) == forvantat

# Tomma, okända eller icke-text-namn ger ValueError
@pytest.mark.parametrize("ogiltigt_namn", ["", "   ", "okänd", 123, None])
def test_validate_coin_name_fel(ogiltigt_namn):
    with pytest.raises(ValueError):
        validate_coin_name(ogiltigt_namn)

# Icke-negativa heltal godkänns
@pytest.mark.parametrize("antal", [0, 1, 5, 768])
def test_validate_amount_ok(antal):
    assert validate_amount(antal) == antal

# Negativt antal ger ValueError
def test_validate_amount_negativt():
    with pytest.raises(ValueError):
        validate_amount(-1)

# Annat än heltal (även bool) ger TypeError
@pytest.mark.parametrize("ogiltigt_antal", [True, False, 1.5, "2", Fraction(1, 2), None])
def test_validate_amount_fel_typ(ogiltigt_antal):
    with pytest.raises(TypeError):
        validate_amount(ogiltigt_antal)

# En giltig ordbok valideras och myntnamnen normaliseras
def test_validate_conversion_input_ok():
    res = validate_conversion_input({"  Mark ": 2, "Öre": 3})
    assert res == {"mark": 2, "öre": 3}

# Tom ordbok eller annan datatyp ger ValueError
@pytest.mark.parametrize("ogiltig_input", [{}, [], "mark", None, 10])
def test_validate_conversion_input_fel(ogiltig_input):
    with pytest.raises(ValueError):
        validate_conversion_input(ogiltig_input)

