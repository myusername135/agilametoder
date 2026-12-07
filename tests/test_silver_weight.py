from fractions import Fraction
import pytest

from silverguiden.silver_weight import SILVER_GRAMS_PER_DALER, silver_weight_per_coin


def test_silver_weight():
    # Kontrollerar basvärde, beräkning och fel vid okänd valör.
    assert SILVER_GRAMS_PER_DALER == Fraction("24.83")
    assert silver_weight_per_coin("daler") == Fraction("24.83")
    assert silver_weight_per_coin("mark") == Fraction("24.83") / 4
    with pytest.raises(ValueError):
        silver_weight_per_coin("krona")
