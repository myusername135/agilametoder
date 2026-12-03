from silverguiden.till_penning import till_penningar
import pytest

def test_daler_och_mark():
    assert till_penningar({"daler": 2, "mark": 1}) == 1728

def test_en_av_varje_valor():
    assert till_penningar({"daler": 1, "mark": 1, "ferding": 1, "öre": 1, "örtug": 1, "fyrk": 1, "penning": 1}) == 1047

def test_5penning():
    assert till_penningar({"penning": 5}) == 5

def test_stor_bokstav():
    assert till_penningar({"Daler": 2}) == 1536
