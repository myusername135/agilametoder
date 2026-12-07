"""Myntordningen 1790 – skilling och reglerna mot daler och öre.

Regler enligt specifikationen:

    1 daler / riksdaler = 48 skilling
    1 daler / riksdaler = 32 öre
    alltså 1 öre = 1,5 skilling och 1 skilling = 2/3 öre

Daler är den gemensamma bryggan mot 1525 års myntordning, där
1 daler = 768 penningar. Det ger 1 skilling = 768 / 48 = 16 penningar.
"""

from fractions import Fraction

from silverguiden.validation_1525 import validate_coin_name

SKILLING_PER_DALER = 48
ORE_PER_DALER = 32
PENNINGAR_PER_DALER = 768

# Värde i penningar för varje valör i 1790 års myntordning, största först.
VALORER_1790 = {
    "daler": PENNINGAR_PER_DALER,
    "öre": PENNINGAR_PER_DALER // ORE_PER_DALER,
    "skilling": PENNINGAR_PER_DALER // SKILLING_PER_DALER,
}


def _valor_1790(valor):
    """Kontrollerar valörens namn och att den ingår i 1790 års myntordning."""
    namn = validate_coin_name(valor)
    if namn == "riksdaler":
        namn = "daler"
    if namn not in VALORER_1790:
        raise ValueError(f"Valören ingår inte i 1790 års myntordning: {valor!r}")
    return namn


def _antal(antal):
    """Kontrollerar att antalet är ett icke-negativt heltal eller bråk."""
    if isinstance(antal, bool) or not isinstance(antal, (int, Fraction)):
        raise TypeError("Antal måste vara ett heltal eller ett bråk (Fraction)")
    if antal < 0:
        raise ValueError("Antal får inte vara negativt")
    return Fraction(antal)


def till_penningar_1790(antal, valor):
    """Räknar om ett antal daler, öre eller skilling till penningar.

    >>> till_penningar_1790(24, "skilling")
    Fraction(384, 1)
    """
    return _antal(antal) * VALORER_1790[_valor_1790(valor)]


def omrakna_1790(antal, fran, till):
    """Räknar om mellan daler, öre och skilling. Svaret är ett exakt bråk.

    >>> omrakna_1790(1, "daler", "skilling")
    Fraction(48, 1)
    >>> omrakna_1790(1, "skilling", "öre")
    Fraction(2, 3)
    """
    return till_penningar_1790(antal, fran) / VALORER_1790[_valor_1790(till)]
