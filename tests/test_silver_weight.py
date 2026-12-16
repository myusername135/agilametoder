from fractions import Fraction
import pytest

from silverguiden.silver_weight import format_silver_weight

from silverguiden.silver_weight import SILVER_GRAMS_PER_DALER, silver_weight_per_coin


def test_silver_weight():
    # Kontrollerar basvärde, beräkning och fel vid okänd valör.
    assert SILVER_GRAMS_PER_DALER == Fraction("24.83")
    assert silver_weight_per_coin("daler") == Fraction("24.83")
    assert silver_weight_per_coin("mark") == Fraction("24.83") / 4
    with pytest.raises(ValueError):
        silver_weight_per_coin("krona")


def test_format_silver_weight():
    # Kontrollerar att silvervikten för en mark visas med tre decimaler och decimalkomma
    weight = silver_weight_per_coin("mark")
    assert weight == Fraction("6.2075")
    assert format_silver_weight(weight) == "6,208 g"
