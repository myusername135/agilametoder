from silverguiden.fran_penning import VALORER
from silverguiden.validation_1525 import validate_conversion_input
from silverguiden.myntordning_1790 import VALORER_1790

# Slår ihop de två ordlistorna till en: valör -> värde i penningar. Även stöd för riksdaler.
VALUTOR = VALORER | VALORER_1790 | {"riksdaler": 768}

def till_penningar(mynt):
    # Räknar om en samling mynt till det totala antalet penningar.
    # mynt: ordlista med valör och antal, t.ex. {"mark": 1, "skilling": 3}
    # Returnerar summan i penningar.
    mynt = validate_conversion_input(mynt)
    summa = 0
    for sort in mynt:
        summa += mynt[sort] * VALUTOR[sort]
    return summa
