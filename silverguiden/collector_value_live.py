from silverguiden.silver_price import get_silver_price
from silverguiden.collector_value import total_collector_value

def live_collector_value(coins):
    # Räknar ut samlarvärdet för en samling mynt med dagens silverpris.
    # coins: lista med mynt, där varje mynt är (valör, präglingsår).
    # Returnerar totalen i kr (silvervärde + ålderspåslag).
    receipt = get_silver_price()
    price = receipt["price_per_gram"]
    total_value = total_collector_value(coins, price)
    return total_value

def recalculate_all(calculations):
    # Räknar om flera kalkyler med samma, färska silverpris.
    # calculations: lista där varje element är en kalkyl (en lista med mynt).
    # Returnerar en lista med ett samlarvärde per kalkyl, i samma ordning.
    receipt = get_silver_price()
    price = receipt["price_per_gram"]
    results = []
    for coins in calculations:
        results.append(total_collector_value(coins, price))
    return results


