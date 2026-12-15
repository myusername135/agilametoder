# Tillåtna myntvalörer enligt 1525 års myntordning
VALID_COINS_1525 = (
    "penning",
    "fyrk",
    "örtug",
    "öre",
    "ferding",
    "mark",
    "daler",
    "riksdaler",
)

# Tillåtna myntvalörer för 1790
VALID_COINS_1790 = (
    "skilling",
)

MENU_COINS = tuple(coin for coin in VALID_COINS_1525 + VALID_COINS_1790 if coin != "riksdaler")

def validate_coin_name(coin_name: str) -> str:
    """Kontrollerar att myntnamnet är en giltig sträng från 1525 års system."""
    if not isinstance(coin_name, str) or not coin_name.strip():
        raise ValueError("Coin name must be a non-empty string.")
    normalized_name = coin_name.strip().lower()
    if normalized_name not in VALID_COINS_1525 and normalized_name not in VALID_COINS_1790:
        raise ValueError(f"Unknown coin denomination: {coin_name}")
    return normalized_name

def validate_amount(amount: int) -> int:
    """Kontrollerar att antalet mynt är ett giltigt icke-negativt heltal."""
    if isinstance(amount, bool) or not isinstance(amount, int):
        raise TypeError("Amount must be an integer.")
    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    return amount

def validate_conversion_input(coins: dict[str, int]) -> dict[str, int]:
    """Validerar en uppsättning mynt och antal inför omräkning."""
    # Kontrollerar att inmatningen är en icke-tom ordbok
    if not isinstance(coins, dict) or len(coins) == 0:
        raise ValueError("Input must be a non-empty dictionary of coins and amounts.")
    validated_coins: dict[str, int] = {}
    for coin_name, amount in coins.items():
        clean_name = validate_coin_name(coin_name)
        clean_amount = validate_amount(amount)
        validated_coins[clean_name] = clean_amount
    return validated_coins
