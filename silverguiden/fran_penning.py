"""Omräkning från penning till övriga valörer (myntordningen 1525)."""

from fractions import Fraction

# Värde i penningar för varje valör, största först.
VALORER = {
    "daler": 768,
    "riksdaler": 768,
    "mark": 192,
    "ferding": 48,
    "öre": 24,
    "skilling": 16,
    "örtug": 8,
    "fyrk": 6,
    "penning": 1,
}


def fran_penningar(penningar, valor):
    """Räknar om penningar till en enskild valör.

    Svaret är ett exakt bråk, t.ex. 8 penningar = 1/3 öre.

    >>> fran_penningar(384, "mark")
    Fraction(2, 1)
    """
    if valor not in VALORER:
        raise ValueError(f"Okänd valör: {valor!r}")
    if penningar < 0:
        raise ValueError("Antal penningar får inte vara negativt")
    return Fraction(penningar) / VALORER[valor]


def vaxla(penningar):
    """Delar upp ett helt antal penningar i valörer, största valören först.

    Bara valörer som faktiskt ingår tas med i svaret.

    >>> vaxla(1000)
    {'daler': 1, 'mark': 1, 'öre': 1, 'örtug': 2}
    """
    if not isinstance(penningar, int) or isinstance(penningar, bool):
        raise TypeError("Antal penningar måste vara ett heltal")
    if penningar < 0:
        raise ValueError("Antal penningar får inte vara negativt")

    resultat = {}
    kvar = penningar
    for valor, varde in VALORER.items():
        antal, kvar = divmod(kvar, varde)
        if antal:
            resultat[valor] = antal
    return resultat
