from fractions import Fraction

from silverguiden.silver_weight import silver_weight_per_coin
from silverguiden.validation_1525 import validate_conversion_input


def total_silver_weight(mynt):
    #Returnerar den totala silvervikten i gram.
    mynt = validate_conversion_input(mynt)
    summa = Fraction(0)

    # Multiplicera vikten per mynt med antalet och lägg till i summan.
    for sort in mynt:
        summa += silver_weight_per_coin(sort) * mynt[sort]

    return summa

