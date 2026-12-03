from silverguiden.fran_penning import VALORER
from silverguiden.validation_1525 import validate_conversion_input

def till_penningar(mynt):
    mynt = validate_conversion_input(mynt)
    summa = 0
    for sort in mynt:
        summa += mynt[sort] * VALORER[sort]
    print(summa)
    return summa
