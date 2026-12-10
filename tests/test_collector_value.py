from datetime import date

import pytest

from silverguiden.collector_value import total_collector_value
from silverguiden.silver_value import silver_value_per_coin


def test_collector_value_for_one_coin():
    year = date.today().year
    silver_value = silver_value_per_coin("daler", 10)

    assert total_collector_value([("daler", year - 1)], 10) == round(silver_value + 10, 2)


def test_collector_value_for_two_coins():
    year = date.today().year
    silver_value = silver_value_per_coin("daler", 10)
    coins = [("daler", year - 1), ("daler", year)]

    assert total_collector_value(coins, 10) == round(silver_value * 2 + 10, 2)


def test_future_year():
    with pytest.raises(ValueError, match="framtiden"):
        total_collector_value([("daler", date.today().year + 1)], 10)


def test_year_as_text():
    with pytest.raises(TypeError, match="heltal"):
        total_collector_value([("daler", str(date.today().year))], 10)