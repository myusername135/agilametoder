import io
from datetime import date

import pytest

from silverguiden import collector_value, meny_samlarvarde
from silverguiden.meny_samlarvarde import berakna_samlarvarde

FARSKT_PRIS = {
    "price_per_gram": 16.86,
    "fetched_at": "2026-12-14 10:00:00",
    "is_cached": False,
    "warning": None,
}

SPARAT_PRIS = {
    "price_per_gram": 16.86,
    "fetched_at": "2026-12-10 18:32:07",
    "is_cached": True,
    "warning": "Varning: Källan svarade inte. Använder sparat pris från 2026-12-10 18:32:07.",
}


class FastDatum(date):
    @classmethod
    def today(cls):
        return cls(2026, 12, 14)


@pytest.fixture(autouse=True)
def ar_2026(monkeypatch):
    # Låser året så att testerna ger samma resultat oavsett när de körs.
    monkeypatch.setattr(meny_samlarvarde, "date", FastDatum)
    monkeypatch.setattr(collector_value, "date", FastDatum)


def _kor_med_inmatningar(monkeypatch, svar, pris=FARSKT_PRIS):
    iterator = iter(svar)
    utskrifter = []

    def fake_input(_prompt=""):
        return next(iterator)

    def fake_print(*args, **kwargs):
        utskrifter.append(" ".join(str(a) for a in args))

    def fake_pris():
        if isinstance(pris, Exception):
            raise pris
        return pris

    # Inget nätverksanrop i testerna: silverpriset ersätts med ett fast värde.
    monkeypatch.setattr(meny_samlarvarde, "get_silver_price", fake_pris)
    berakna_samlarvarde(input_func=fake_input, print_func=fake_print)
    return "\n".join(utskrifter)


def test_daler_fran_1790_enligt_specifikationen(monkeypatch):
    # daler/riksdaler (7), präglad 1790, silverpris 16,86 kr/g
    output = _kor_med_inmatningar(monkeypatch, ["7", "1790"])
    assert "Metallvärde: 418,63 kr" in output
    assert "Ålderspåslag: 2 360,00 kr (236 år x 10 kr)" in output
    assert "Samlarvärde: 2 778,63 kr" in output


@pytest.mark.parametrize(
    "val, metallvarde, samlarvarde",
    [
        ("4", "13,08 kr", "2 373,08 kr"),  # öre
        ("8", "8,72 kr", "2 368,72 kr"),  # skilling
    ],
)
def test_ore_och_skilling_enligt_specifikationen(monkeypatch, val, metallvarde, samlarvarde):
    output = _kor_med_inmatningar(monkeypatch, [val, "1790"])
    assert f"Metallvärde: {metallvarde}" in output
    assert f"Samlarvärde: {samlarvarde}" in output


def test_visar_silverpris_och_nar_det_hamtades(monkeypatch):
    output = _kor_med_inmatningar(monkeypatch, ["7", "1790"])
    assert "Silverpris: 16,86 kr/g (hämtat 2026-12-14 10:00:00)" in output
    assert "Varning" not in output


def test_varnar_nar_sparat_pris_anvands(monkeypatch):
    output = _kor_med_inmatningar(monkeypatch, ["7", "1790"], pris=SPARAT_PRIS)
    assert "hämtat 2026-12-10 18:32:07" in output
    assert "Varning: Källan svarade inte. Använder sparat pris" in output
    assert "Samlarvärde: 2 778,63 kr" in output


def test_mynt_praglat_i_ar_far_inget_alderspaslag(monkeypatch):
    output = _kor_med_inmatningar(monkeypatch, ["7", "2026"])
    assert "Ålderspåslag: 0,00 kr (0 år x 10 kr)" in output
    assert "Samlarvärde: 418,63 kr" in output


def test_menyn_visar_inte_riksdaler_som_dubblett(monkeypatch):
    # Riksdaler är samma mynt som daler och visas därför inte som eget val.
    output = _kor_med_inmatningar(monkeypatch, ["7", "1790"])
    assert "7. daler" in output
    assert "8. skilling" in output
    assert "riksdaler" not in output


def test_ogiltiga_inmatningar(monkeypatch):
    output = _kor_med_inmatningar(monkeypatch, [
        "abc",
        "99",
        "7",
        "sjuttonhundra",
        "0",
        "2027",
        "1790",
    ])
    assert "Ogiltigt val. Ange ett nummer." in output
    assert "Ange ett nummer mellan 1 och 8" in output
    assert "Ogiltigt årtal" in output
    assert "större än 0" in output
    assert "framtiden" in output
    assert "Samlarvärde: 2 778,63 kr" in output


def test_avbryter_om_silverpris_saknas(monkeypatch):
    fel = RuntimeError("Kunde inte hämta aktuellt silverpris och det finns inget sparat pris.")
    # Inga inmatningar ges: menyvalet ska avslutas innan något frågas.
    output = _kor_med_inmatningar(monkeypatch, [], pris=fel)
    assert "Kunde inte hämta silverpris" in output
    assert "Samlarvärde" not in output


def test_menyval_3_anropas_fran_main(monkeypatch, capsys):
    import main

    # Menyval 3, daler/riksdaler, präglingsår 1790 och sedan Avsluta.
    monkeypatch.setattr("sys.stdin", io.StringIO("3\n7\n1790\n4\n"))
    monkeypatch.setattr(meny_samlarvarde, "get_silver_price", lambda: FARSKT_PRIS)

    main.main()

    assert "Samlarvärde: 2 778,63 kr" in capsys.readouterr().out
