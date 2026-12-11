"""Verifierar värderingen mot räkneexemplet i specifikationen för iteration 4.

Exemplet gäller silverpris 16,86 kr/g år 2026 och mynt präglade år 1790.
"""

from datetime import date

import pytest

from silverguiden import collector_value
from silverguiden.collector_value import total_collector_value
from silverguiden.silver_value import silver_value_per_coin

SILVERPRIS = 16.86
EXEMPELAR = 2026
PRAGLINGSAR = 1790
ALDERSPASLAG = 2360.00

# Valör, silvervärde och totalt samlarvärde enligt specifikationens tabell (kr).
SPECIFIKATION = [
    ("riksdaler", 418.63, 2778.63),
    ("öre", 13.08, 2373.08),
    ("skilling", 8.72, 2368.72),
]


def las_fast_ar(monkeypatch, ar):
    """Låser dagens datum så att testerna ger samma resultat oavsett när de körs."""

    class FastDatum(date):
        @classmethod
        def today(cls):
            return cls(ar, 1, 1)

    monkeypatch.setattr(collector_value, "date", FastDatum)


@pytest.fixture
def ar_2026(monkeypatch):
    las_fast_ar(monkeypatch, EXEMPELAR)


@pytest.mark.parametrize("valor, silvervarde, _samlarvarde", SPECIFIKATION)
def test_silvervarde_enligt_specifikationen(valor, silvervarde, _samlarvarde):
    assert silver_value_per_coin(valor, SILVERPRIS) == pytest.approx(silvervarde)


@pytest.mark.parametrize("valor, _silvervarde, samlarvarde", SPECIFIKATION)
def test_samlarvarde_enligt_specifikationen(ar_2026, valor, _silvervarde, samlarvarde):
    assert total_collector_value([(valor, PRAGLINGSAR)], SILVERPRIS) == pytest.approx(samlarvarde)


@pytest.mark.parametrize("valor, silvervarde, _samlarvarde", SPECIFIKATION)
def test_alderspaslag_for_mynt_fran_1790_ar_2360_kr(ar_2026, valor, silvervarde, _samlarvarde):
    samlarvarde = total_collector_value([(valor, PRAGLINGSAR)], SILVERPRIS)

    assert (EXEMPELAR - PRAGLINGSAR) * 10 == ALDERSPASLAG
    assert samlarvarde - silvervarde == pytest.approx(ALDERSPASLAG)


def test_daler_ger_samma_varde_som_riksdaler(ar_2026):
    assert silver_value_per_coin("daler", SILVERPRIS) == pytest.approx(418.63)
    assert total_collector_value([("daler", PRAGLINGSAR)], SILVERPRIS) == pytest.approx(2778.63)


def test_totalt_samlarvarde_for_alla_tre_mynten(ar_2026):
    mynt = [(valor, PRAGLINGSAR) for valor, _, _ in SPECIFIKATION]

    # 2 778,63 + 2 373,08 + 2 368,72 kr.
    assert total_collector_value(mynt, SILVERPRIS) == pytest.approx(7520.43)


def test_mynt_praglat_samma_ar_far_inget_alderspaslag(ar_2026):
    assert total_collector_value([("riksdaler", EXEMPELAR)], SILVERPRIS) == pytest.approx(418.63)


def test_alderspaslaget_okar_med_10_kr_nasta_ar(monkeypatch):
    las_fast_ar(monkeypatch, EXEMPELAR + 1)

    assert total_collector_value([("riksdaler", PRAGLINGSAR)], SILVERPRIS) == pytest.approx(2788.63)
