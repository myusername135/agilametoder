"""Beräkning av ett mynts silvervärde utifrån aktuellt silverpris."""

from silverguiden.silver_weight import silver_weight_per_coin


def silver_value_per_coin(denomination: str, silver_price_per_gram) -> float:
    """Beräknar silvervärdet för ett mynt avrundat till två decimaler."""
    if isinstance(silver_price_per_gram, bool) or not isinstance(
        silver_price_per_gram, (int, float)
    ):
        raise TypeError("Silverpriset måste vara ett tal (kr/g).")

    if silver_price_per_gram < 0:
        raise ValueError("Silverpriset får inte vara negativt.")

    # Hämta exakt vikt (Fraction) utan avrundning i mellansteg.
    weight_grams = silver_weight_per_coin(denomination)

    # Multiplicera först och avrunda till två decimaler i slutresultatet.
    exact_value = float(weight_grams) * float(silver_price_per_gram)
    return round(exact_value, 2)
