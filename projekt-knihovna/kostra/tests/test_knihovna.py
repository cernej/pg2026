from datetime import date

import pytest

from knihovna import (
    DVD,
    Casopis,
    Ctenar,
    CtenarNenalezen,
    Kniha,
    Knihovna,
    KnihovnaError,
    LimitVypujcekPrekrocen,
    PolozkaNedostupna,
    PolozkaNenalezena,
    VypujckaNenalezena,
)

DNES = date(2026, 12, 1)


@pytest.fixture
def knihovna():
    """Každý test dostane čerstvou knihovnu se stejnými daty."""
    k = Knihovna("Testovací")
    k.pridej_polozku(Kniha("K1", "R.U.R.", 1920, "Karel Čapek", 112))
    k.pridej_polozku(Kniha("K2", "Babička", 1855, "Božena Němcová", 288))
    k.pridej_polozku(Casopis("C1", "Vesmír", 2026, 11))
    k.pridej_polozku(DVD("D1", "Kolja", 1996, 105))
    k.registruj_ctenare(Ctenar("A1", "Jana", "jana@example.com"))
    k.registruj_ctenare(Ctenar("A2", "Petr", "petr@example.com"))
    return k


def test_dunder_metody(knihovna):
    assert len(knihovna) == 4
    assert "K1" in knihovna
    assert "X9" not in knihovna
    assert {p.kod for p in knihovna} == {"K1", "K2", "C1", "D1"}


def test_nelze_pridat_dva_stejne_kody(knihovna):
    with pytest.raises(ValueError):
        knihovna.pridej_polozku(Kniha("K1", "Jiná", 2000, "X", 1))


def test_hledani_ignoruje_velikost_pismen(knihovna):
    nalezeno = knihovna.hledej("čapek")
    assert [p.kod for p in nalezeno] == ["K1"]


def test_vypujcka_a_vraceni(knihovna):
    vypujcka = knihovna.vypujc("K1", "A1", dnes=DNES)
    assert not knihovna.je_dostupna("K1")
    assert vypujcka.datum_do == date(2026, 12, 31)
    assert knihovna.vrat("K1", dnes=DNES) == 0
    assert knihovna.je_dostupna("K1")


def test_vypujcena_polozka_nejde_pujcit_znovu(knihovna):
    knihovna.vypujc("K1", "A1", dnes=DNES)
    with pytest.raises(PolozkaNedostupna):
        knihovna.vypujc("K1", "A2", dnes=DNES)


@pytest.mark.parametrize("kod, prukaz, vyjimka", [
    ("X9", "A1", PolozkaNenalezena),
    ("K1", "Z9", CtenarNenalezen),
])
def test_neexistujici_polozka_nebo_ctenar(knihovna, kod, prukaz, vyjimka):
    with pytest.raises(vyjimka):
        knihovna.vypujc(kod, prukaz, dnes=DNES)


def test_vsechny_vyjimky_maji_spolecneho_predka(knihovna):
    with pytest.raises(KnihovnaError):
        knihovna.vrat("K1")


def test_vraceni_nevypujcene_polozky(knihovna):
    with pytest.raises(VypujckaNenalezena):
        knihovna.vrat("K1", dnes=DNES)


def test_limit_vypujcek(knihovna):
    for kod in ["K1", "K2", "C1"]:
        knihovna.vypujc(kod, "A1", dnes=DNES)
    with pytest.raises(LimitVypujcekPrekrocen):
        knihovna.vypujc("D1", "A1", dnes=DNES)


def test_po_terminu_a_pokuta(knihovna):
    knihovna.vypujc("C1", "A1", dnes=date(2026, 11, 1))   # vrátit do 8. 11.
    knihovna.vypujc("K1", "A2", dnes=date(2026, 11, 1))   # vrátit do 1. 12.
    po_terminu = knihovna.po_terminu(dnes=date(2026, 11, 20))
    assert [v.polozka.kod for v in po_terminu] == ["C1"]
    assert knihovna.vrat("C1", dnes=date(2026, 11, 20)) == 12 * 5
