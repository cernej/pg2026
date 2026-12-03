import pytest

from knihovna import DVD, Casopis, Kniha, Polozka, vytvor_polozku


def test_abstraktni_tridu_nelze_instancovat():
    with pytest.raises(TypeError):
        Polozka("X1", "Něco", 2000)


@pytest.mark.parametrize("trida, argumenty, dni", [
    (Kniha, ("K1", "R.U.R.", 1920, "Karel Čapek", 112), 30),
    (Casopis, ("C1", "Vesmír", 2026, 11), 7),
    (DVD, ("D1", "Kolja", 1996, 105), 14),
])
def test_vypujcni_doba_podle_typu(trida, argumenty, dni):
    polozka = trida(*argumenty)
    assert polozka.vypujcni_doba() == dni


def test_str_obsahuje_kod_a_popis():
    kniha = Kniha("K1", "R.U.R.", 1920, "Karel Čapek", 112)
    assert str(kniha) == "[K1] Kniha: Karel Čapek – R.U.R. (1920), 112 stran"


def test_polozky_se_stejnym_kodem_jsou_si_rovny():
    assert Kniha("K1", "A", 2000, "X", 10) == Kniha("K1", "B", 2001, "Y", 20)
    assert Kniha("K1", "A", 2000, "X", 10) != Kniha("K2", "A", 2000, "X", 10)


def test_to_dict_a_zpet_pres_factory():
    puvodni = DVD("D1", "Kolja", 1996, 105)
    kopie = vytvor_polozku(puvodni.to_dict())
    assert isinstance(kopie, DVD)
    assert kopie.delka_min == 105
    assert kopie == puvodni


def test_factory_odmitne_neznamy_typ():
    with pytest.raises(ValueError):
        vytvor_polozku({"typ": "Gramofon", "kod": "G1", "nazev": "?", "rok": 1950})
