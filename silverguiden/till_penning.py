from silverguiden.fran_penning import VALORER
from silverguiden.validation_1525 import validate_conversion_input
from silverguiden.myntordning_1790 import VALORER_1790

VALUTOR = VALORER | VALORER_1790

def till_penningar(mynt):
    mynt = validate_conversion_input(mynt)
    summa = 0
    for sort in mynt:
        summa += mynt[sort] * VALUTOR[sort]
    return summa
