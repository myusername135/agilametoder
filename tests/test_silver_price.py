import json
import pytest
from silverguiden.silver_price import get_silver_price

# Livepris hämtas, är större än 0 och sparas i cachefilen (kräver internet)
def test_get_silver_price_live(tmp_path):
    cache_file = tmp_path / "cache.json"
    result = get_silver_price(cache_file=str(cache_file))

    assert result["price_per_gram"] > 0
    assert result["is_cached"] is False
    assert cache_file.exists()
    print(f"OK - Livepris hämtat: {result['price_per_gram']} kr/g ({result['fetched_at']})")

# Om källan inte svarar används det senast sparade priset med en varning
def test_get_silver_price_uses_cache_on_error(tmp_path):
    cache_file = tmp_path / "cache.json"
    cache_file.write_text(
        json.dumps([{"price_per_gram": 15.25, "fetched_at": "2026-12-10 10:00:00"}]),
        encoding="utf-8",
    )

    result = get_silver_price(url="http://ogiltig.local", cache_file=str(cache_file))

    assert result["price_per_gram"] == 15.25
    assert result["is_cached"] is True
    assert "Varning:" in result["warning"]
    print(f"OK - Fallback till cache fungerar: {result['warning']}")

# Om källan inte svarar och cache saknas kastas RuntimeError
def test_get_silver_price_error_without_cache(tmp_path):
    cache_file = tmp_path / "missing.json"

    with pytest.raises(RuntimeError):
        get_silver_price(url="http://ogiltig.local", cache_file=str(cache_file))
    print("OK - Fel kastas korrekt när cache saknas")
