"""Silvervikt i gram för ett enskilt mynt per valör (1525 och 1790)."""

from fractions import Fraction

from silverguiden.fran_penning import VALORER as COINS_1525
from silverguiden.myntordning_1790 import PENNINGAR_PER_DALER, VALORER_1790 as COINS_1790
from silverguiden.validation_1525 import validate_coin_name

# Basvärde: silvervikt i gram för 1 daler / riksdaler (på ett ställe i koden).
SILVER_GRAMS_PER_DALER = Fraction("24.83")

# Värde i penningar för varje känd valör (1525 och 1790).
COIN_VALUES_IN_PENNINGAR = {}

for name, value in COINS_1525.items():
    COIN_VALUES_IN_PENNINGAR[name.lower()] = value

for name, value in COINS_1790.items():
    COIN_VALUES_IN_PENNINGAR[name.lower()] = value

COIN_VALUES_IN_PENNINGAR["riksdaler"] = PENNINGAR_PER_DALER


def silver_weight_per_coin(denomination: str) -> Fraction:
    """Returnerar silvervikten i gram (som exakt Fraction) för ett mynt av given valör."""
    clean_name = validate_coin_name(denomination)
    if clean_name not in COIN_VALUES_IN_PENNINGAR:
        raise ValueError(f"Unknown coin denomination: {denomination}")

    # Andel av en daler beräknas via gemensam bas i penningar.
    share_of_daler = Fraction(COIN_VALUES_IN_PENNINGAR[clean_name], PENNINGAR_PER_DALER)
    return SILVER_GRAMS_PER_DALER * share_of_daler


def format_silver_weight(weight):
    # Visa silvervikten med tre decimaler och decimalkomma.
    return f"{round(float(weight) + 1e-9, 3):.3f} g".replace(".", ",")
