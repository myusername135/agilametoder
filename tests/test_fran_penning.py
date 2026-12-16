"""Tester för omräkning från penning till övriga valörer."""

from fractions import Fraction

import pytest

from silverguiden.fran_penning import VALORER, fran_penningar, vaxla

# Värden ur kundens specifikation för myntordningen 1525.
SPECIFIKATION = {
    "penning": 1,
    "fyrk": 6,
    "örtug": 8,
    "öre": 24,
    "ferding": 48,
    "mark": 192,
    "daler": 768,
}


# Valörer ur 1790 års myntordning som också går att räkna om till.
SPECIFIKATION_1790 = {
    "riksdaler": 768,
    "skilling": 16,
}


def test_valorer_foljer_specifikationen():
    assert VALORER == {**SPECIFIKATION, **SPECIFIKATION_1790}


@pytest.mark.parametrize(
    "penningar, valor, forvantat",
    [
        (16, "skilling", 1),
        (768, "skilling", 48),
        (384, "skilling", 24),
        (768, "riksdaler", 1),
    ],
)
def test_fran_penningar_1790(penningar, valor, forvantat):
    assert fran_penningar(penningar, valor) == forvantat


@pytest.mark.parametrize("valor, penningar", SPECIFIKATION.items())
def test_en_av_varje_valor(valor, penningar):
    assert fran_penningar(penningar, valor) == 1


@pytest.mark.parametrize(
    "penningar, valor, forvantat",
    [
        (384, "mark", 2),
        (768, "mark", 4),
        (768, "öre", 32),
        (48, "öre", 2),
        (6, "öre", Fraction(1, 4)),
        (8, "öre", Fraction(1, 3)),
        (48, "mark", Fraction(1, 4)),
        (1, "daler", Fraction(1, 768)),
        (0, "daler", 0),
    ],
)
def test_fran_penningar(penningar, valor, forvantat):
    assert fran_penningar(penningar, valor) == forvantat


def test_fran_penningar_okand_valor():
    with pytest.raises(ValueError, match="Okänd valör"):
        fran_penningar(10, "krona")


def test_fran_penningar_negativt_antal():
    with pytest.raises(ValueError):
        fran_penningar(-1, "öre")


@pytest.mark.parametrize(
    "penningar, forvantat",
    [
        (0, {}),
        (1, {"penning": 1}),
        (7, {"fyrk": 1, "penning": 1}),
        (767, {"mark": 3, "ferding": 3, "öre": 1, "örtug": 2, "fyrk": 1, "penning": 1}),
        (768, {"daler": 1}),
        (1000, {"daler": 1, "mark": 1, "öre": 1, "örtug": 2}),
    ],
)
def test_vaxla(penningar, forvantat):
    assert vaxla(penningar) == forvantat


def test_vaxla_bevarar_vardet():
    for penningar in range(2000):
        summa = sum(antal * VALORER[valor] for valor, antal in vaxla(penningar).items())
        assert summa == penningar


def test_vaxla_storsta_valoren_forst():
    assert list(vaxla(767)) == ["mark", "ferding", "öre", "örtug", "fyrk", "penning"]


def test_vaxla_negativt_antal():
    with pytest.raises(ValueError):
        vaxla(-1)


@pytest.mark.parametrize("penningar", [1.5, "10", True, Fraction(3, 2)])
def test_vaxla_kraver_heltal(penningar):
    with pytest.raises(TypeError):
        vaxla(penningar)
