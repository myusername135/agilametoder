from silverguiden.silver_price import get_silver_price
from silverguiden.collector_value import total_collector_value

def live_collector_value(coins):
    receipt = get_silver_price()
    price = receipt["price_per_gram"]
    total_value = total_collector_value(coins, price)
    return total_value

def recalculate_all(calculations):
    receipt = get_silver_price()
    price = receipt["price_per_gram"]
    results = []
    for coins in calculations:
        results.append(total_collector_value(coins, price))
    return results


