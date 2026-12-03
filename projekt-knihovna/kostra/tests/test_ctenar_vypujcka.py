from datetime import date

import pytest

from knihovna import Casopis, Ctenar, Kniha, Vypujcka


def test_ctenar_odmitne_neplatny_email():
    with pytest.raises(ValueError):
        Ctenar("A1", "Jana", "jana-bez-zavinace")


def test_email_lze_zmenit_jen_na_platny():
    ctenar = Ctenar("A1", "Jana", "jana@example.com")
    ctenar.email = "nova@example.com"
    assert ctenar.email == "nova@example.com"
    with pytest.raises(ValueError):
        ctenar.email = "spatne"


def test_termin_vraceni_zavisi_na_typu_polozky():
    ctenar = Ctenar("A1", "Jana", "jana@example.com")
    kniha = Vypujcka(Kniha("K1", "R.U.R.", 1920, "Čapek", 112), ctenar, date(2026, 11, 1))
    casopis = Vypujcka(Casopis("C1", "Vesmír", 2026, 11), ctenar, date(2026, 11, 1))
    assert kniha.datum_do == date(2026, 12, 1)
    assert casopis.datum_do == date(2026, 11, 8)


def test_pokuta_za_pozdni_vraceni():
    ctenar = Ctenar("A1", "Jana", "jana@example.com")
    v = Vypujcka(Casopis("C1", "Vesmír", 2026, 11), ctenar, date(2026, 11, 1))
    assert v.pokuta(date(2026, 11, 8)) == 0          # poslední den je ještě v pořádku
    assert v.pokuta(date(2026, 11, 10)) == 2 * Vypujcka.POKUTA_ZA_DEN
    assert v.je_po_terminu(date(2026, 11, 10))
