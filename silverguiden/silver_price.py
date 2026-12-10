from datetime import datetime
import json
import os
import re
import requests

API_URL = "https://www.libertysilver.se/"
CACHE_FILE = "silver_price_cache.json"


def _load_history(cache_file):
    # Läser sparad prishistorik från JSON-filen om den finns.
    if not os.path.exists(cache_file):
        return []
    with open(cache_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def get_silver_price(url=API_URL, cache_file=CACHE_FILE):
    # Hämtar aktuellt silverpris (kr/g), sparar i historik och använder senaste pris vid fel.
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        match = re.search(
            r'<tr[^>]*class="[^"]*pmpriceGR[^"]*"[^>]*>(?:(?!</tr>).)*?Silver(?:(?!</tr>).)*?class="pmpricePrice"[^>]*>\s*([\d\s,]+)\s*kr\s*</td>',
            response.text,
            flags=re.IGNORECASE | re.DOTALL,
        )
        if not match:
            raise ValueError("Priset för silver i gram hittades inte.")
        price = float(match.group(1).replace(" ", "").replace(",", "."))

        if price <= 0:
            raise ValueError("Priset måste vara större än 0.")

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        history = _load_history(cache_file)
        history.append({"price_per_gram": price, "fetched_at": now})

        with open(cache_file, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2)

        return {
            "price_per_gram": price,
            "fetched_at": now,
            "is_cached": False,
            "warning": None,
        }
    except Exception:
        history = _load_history(cache_file)
        if not history:
            raise RuntimeError("Kunde inte hämta aktuellt silverpris och det finns inget sparat pris.")

        saved = history[-1]
        return {
            "price_per_gram": float(saved["price_per_gram"]),
            "fetched_at": str(saved["fetched_at"]),
            "is_cached": True,
            "warning": f"Varning: Källan svarade inte. Använder sparat pris från {saved['fetched_at']}.",
        }
