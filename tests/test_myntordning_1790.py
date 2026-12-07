"""Tester för skilling och reglerna i 1790 års myntordning."""

from fractions import Fraction

import pytest

from silverguiden.fran_penning import fran_penningar
from silverguiden.myntordning_1790 import (
    ORE_PER_DALER,
    SKILLING_PER_DALER,
    VALORER_1790,
    omrakna_1790,
    till_penningar_1790,
)


def test_regler_enligt_specifikationen():
    assert SKILLING_PER_DALER == 48
    assert ORE_PER_DALER == 32
    assert VALORER_1790 == {"daler": 768, "öre": 24, "skilling": 16}


@pytest.mark.parametrize(
    "antal, fran, till, forvantat",
    [
        (1, "daler", "skilling", 48),
        (1, "daler", "öre", 32),
        (1, "öre", "skilling", Fraction(3, 2)),
        (1, "skilling", "öre", Fraction(2, 3)),
        (1, "skilling", "daler", Fraction(1, 48)),
        (1, "öre", "daler", Fraction(1, 32)),
        (24, "skilling", "daler", Fraction(1, 2)),
        (24, "skilling", "öre", 16),
        (3, "skilling", "öre", 2),
        (0, "skilling", "daler", 0),
        (Fraction(1, 2), "daler", "skilling", 24),
    ],
)
def test_omrakna_1790(antal, fran, till, forvantat):
    assert omrakna_1790(antal, fran, till) == forvantat


@pytest.mark.parametrize("valor", ["daler", "öre", "skilling"])
def test_omrakna_till_samma_valor(valor):
    assert omrakna_1790(7, valor, valor) == 7


@pytest.mark.parametrize(
    "antal, valor, forvantat",
    [
        (1, "skilling", 16),
        (1, "öre", 24),
        (1, "daler", 768),
        (24, "skilling", 384),
        (48, "skilling", 768),
    ],
)
def test_till_penningar_1790(antal, valor, forvantat):
    assert till_penningar_1790(antal, valor) == forvantat


def test_riksdaler_ar_samma_som_daler():
    assert omrakna_1790(1, "riksdaler", "skilling") == 48
    assert omrakna_1790(48, "skilling", "Riksdaler") == 1


def test_stora_bokstaver_och_blanksteg():
    assert omrakna_1790(1, " Daler ", "SKILLING") == 48


@pytest.mark.parametrize("valor", ["mark", "ferding", "örtug", "fyrk", "penning"])
def test_valorer_fran_1525_avvisas(valor):
    with pytest.raises(ValueError, match="1790"):
        omrakna_1790(1, valor, "skilling")
    with pytest.raises(ValueError, match="1790"):
        omrakna_1790(1, "skilling", valor)


@pytest.mark.parametrize("valor", ["krona", "", None])
def test_okand_valor(valor):
    with pytest.raises(ValueError):
        till_penningar_1790(1, valor)


def test_negativt_antal():
    with pytest.raises(ValueError):
        till_penningar_1790(-1, "skilling")


@pytest.mark.parametrize("antal", [1.5, "2", True, None])
def test_fel_typ_pa_antal(antal):
    with pytest.raises(TypeError):
        till_penningar_1790(antal, "skilling")


def test_24_skilling_motsvarar_exemplet_i_specifikationen():
    penningar = till_penningar_1790(24, "skilling")

    assert penningar == 384
    assert omrakna_1790(24, "skilling", "daler") == Fraction(1, 2)
    assert omrakna_1790(24, "skilling", "öre") == 16
    assert fran_penningar(penningar, "mark") == 2


@pytest.mark.parametrize(
    "valor, forvantad_andel",
    [
        ("daler", Fraction(1, 1)),
        ("mark", Fraction(1, 4)),
        ("ferding", Fraction(1, 16)),
        ("öre", Fraction(1, 32)),
        ("skilling", Fraction(1, 48)),
        ("örtug", Fraction(1, 96)),
        ("fyrk", Fraction(1, 128)),
        ("penning", Fraction(1, 768)),
    ],
)
def test_andelar_av_en_daler_enligt_specifikationen(valor, forvantad_andel):
    if valor == "skilling":
        andel = omrakna_1790(1, "skilling", "daler")
    else:
        antal_av_valoren_per_daler = fran_penningar(768, valor)
        andel = Fraction(1, 1) / antal_av_valoren_per_daler

    assert andel == forvantad_andel