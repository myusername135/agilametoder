from datetime import date

from silverguiden.silver_value import silver_value_per_coin


def total_collector_value(coins, silver_price_per_gram):
    current_year = date.today().year
    total = 0

    # Varje mynt anges med valör och präglingsår.
    for denomination, mint_year in coins:
        if type(mint_year) is not int:
            raise TypeError("Präglingsåret måste vara ett heltal.")
        if mint_year > current_year:
            raise ValueError("Präglingsåret får inte ligga i framtiden.")

        # Lägg till 10 kr per år på myntets silvervärde.
        age = current_year - mint_year
        age_premium = age * 10
        silver_value = silver_value_per_coin(denomination, silver_price_per_gram)
        total += silver_value + age_premium

    return round(total, 2)