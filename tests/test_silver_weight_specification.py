"""Verifierar silvervikten mot värdena i specifikationen för iteration 3."""

from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

import pytest

from silverguiden.silver_weight import silver_weight_per_coin
from silverguiden.total_silver_weight import total_silver_weight


def avrunda_gram(vikt: Fraction) -> Decimal:
    """Avrundar en exakt vikt till tre decimaler, som i specifikationens tabell."""
    exakt = Decimal(vikt.numerator) / Decimal(vikt.denominator)
    return exakt.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


# Silvervikt per mynt enligt specifikationens tabell (gram, tre decimaler).
SPECIFIKATION = [
    ("daler", "24.830"),
    ("riksdaler", "24.830"),
    ("mark", "6.208"),
    ("ferding", "1.552"),
    ("öre", "0.776"),
    ("skilling", "0.517"),
    ("örtug", "0.259"),
    ("fyrk", "0.194"),
    ("penning", "0.032"),
]


@pytest.mark.parametrize("valor, gram", SPECIFIKATION)
def test_silvervikt_per_valor_enligt_specifikationen(valor, gram):
    assert avrunda_gram(silver_weight_per_coin(valor)) == Decimal(gram)


@pytest.mark.parametrize("valor", ["daler", "riksdaler"])
def test_en_daler_ar_exakt_24_83_gram(valor):
    assert silver_weight_per_coin(valor) == Fraction("24.83")


@pytest.mark.parametrize(
    "valor, delar_per_daler",
    [("mark", 4), ("ferding", 16), ("öre", 32), ("skilling", 48), ("örtug", 96), ("fyrk", 128), ("penning", 768)],
)
def test_silvervikt_ar_24_83_gram_delat_med_antal_per_daler(valor, delar_per_daler):
    assert silver_weight_per_coin(valor) == Fraction("24.83") / delar_per_daler


def test_blandade_mynt_som_tillsammans_ar_en_daler():
    # 2 mark (1525) + 24 skilling (1790) = 1/2 + 1/2 daler.
    assert total_silver_weight({"mark": 2, "skilling": 24}) == Fraction("24.83")


def test_blandad_uppsattning_mynt_fran_bada_myntordningarna():
    mynt = {"daler": 1, "mark": 1, "öre": 1, "skilling": 1}

    # 768 + 192 + 24 + 16 = 1000 penningar av dalerns 768.
    assert total_silver_weight(mynt) == Fraction("24.83") * Fraction(1000, 768)
    assert avrunda_gram(total_silver_weight(mynt)) == Decimal("32.331")


def test_total_vikt_ar_summan_av_vikten_per_mynt():
    mynt = {"mark": 3, "öre": 5, "skilling": 7, "penning": 11}
    summa = sum(silver_weight_per_coin(valor) * antal for valor, antal in mynt.items())

    assert total_silver_weight(mynt) == summa
