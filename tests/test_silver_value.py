import pytest

from silverguiden.silver_value import silver_value_per_coin
from silverguiden.silver_weight import SILVER_GRAMS_PER_DALER

# Alla kända valörer ger ett icke-negativt decimaltal
@pytest.mark.parametrize(
    "coin",
    [
        "penning",
        "fyrk",
        "örtug",
        "öre",
        "ferding",
        "mark",
        "daler",
        "riksdaler",
        "skilling",
        "  Daler ",
    ],
)
def test_silver_value_all_known_coins_1525_and_1790(coin):
    result = silver_value_per_coin(coin, 10)
    assert isinstance(result, float)
    assert result >= 0.0

# Kontrollerar beräkningen och avrundningen till två decimaler (skilling, 3 kr/g)
def test_silver_value_calculation_and_final_rounding():
    expected = round(float(SILVER_GRAMS_PER_DALER / 48) * 3, 2)
    assert silver_value_per_coin("skilling", 3) == expected

# Olika silverpris ger olika värde, priset är inte hårdkodat
def test_silver_value_price_not_hardcoded():
    assert silver_value_per_coin("daler", 5) != silver_value_per_coin("daler", 20)

# Negativt pris ger ValueError
@pytest.mark.parametrize("bad_price", [-1, -0.01])
def test_silver_value_rejects_negative_price(bad_price):
    with pytest.raises(ValueError):
        silver_value_per_coin("mark", bad_price)

# Pris som inte är ett tal ger TypeError
@pytest.mark.parametrize("bad_type", [True, False, None, "10", [10]])
def test_silver_value_rejects_invalid_price_type(bad_type):
    with pytest.raises(TypeError):
        silver_value_per_coin("mark", bad_type)

# Okänd eller ogiltig valör ger ValueError
@pytest.mark.parametrize("bad_coin", ["krona", "", "   ", 123, None])
def test_silver_value_rejects_invalid_coin(bad_coin):
    with pytest.raises(ValueError):
        silver_value_per_coin(bad_coin, 10)
