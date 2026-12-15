from silverguiden.validation_1525 import VALID_COINS_1525, VALID_COINS_1790
from silverguiden.till_penning import till_penningar
from silverguiden.fran_penning import fran_penningar

VALID_COINS = VALID_COINS_1525 + VALID_COINS_1790

def omrakna_mynt():
    print("=== Räkna om mynt ===")
    while True:
        try:
            for number, name in enumerate(VALID_COINS, start=1):
                print(f"    {number}. {name}")
            coin_choice = int(input("Vilken valör vill du välja?\n>> "))
            if coin_choice < 1 or coin_choice > len(VALID_COINS):
                print("Ogiltigt val: Måste vara inom rätt intervall.")
                continue
        except ValueError:
            print("Ogiltig val: Enbart siffror tillåtna")
            continue
        if coin_choice >= 1 and coin_choice <= len(VALID_COINS):
            from_coin = VALID_COINS[coin_choice-1]
            break

    while True:
        try:
            coin_amount = int(input(f"Hur många {from_coin} vill du konvertera?\n>> "))
            if coin_amount <= 0:
                print("Felaktigt val: Måste vara ett heltal")
                continue
        except ValueError:
            print("Ogiltigt val: Enbart siffror tillåtna")
            continue
        break

    while True:
        try:
            for number, name in enumerate(VALID_COINS, start=1):
                print(f"    {number}. {name}")
            coin_convert = int(input("Till vilken valör?\n>> "))
            if coin_convert < 1 or coin_convert > len(VALID_COINS):
                print("Ogiltigt val: Måste vara inom rätt intervall.")
                continue
        except ValueError:
            print("Ogiltig val: Enbart siffror tillåtna")
            continue
        if coin_convert >= 1 and coin_convert <= len(VALID_COINS):
            to_coin = VALID_COINS[coin_convert -1]
            break

    coins_to_convert = {from_coin: coin_amount}
    coins_converted = till_penningar(coins_to_convert)
    result = fran_penningar(coins_converted, to_coin)
    print(f"{coin_amount} {from_coin} = {result} {to_coin}")
