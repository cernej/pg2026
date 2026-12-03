from datetime import date

from knihovna import Casopis, Ctenar, Kniha, Knihovna
from knihovna.uloziste import nacti, uloz


def test_ulozeni_a_nacteni_zachova_data(tmp_path):
    # tmp_path je vestavěná fixture pytestu: dočasná složka pro každý test
    k = Knihovna("Testovací")
    k.pridej_polozku(Kniha("K1", "R.U.R.", 1920, "Karel Čapek", 112))
    k.pridej_polozku(Casopis("C1", "Vesmír", 2026, 11))
    k.registruj_ctenare(Ctenar("A1", "Jana", "jana@example.com"))
    k.vypujc("C1", "A1", dnes=date(2026, 11, 1))

    soubor = tmp_path / "knihovna.json"
    uloz(k, soubor)
    nactena = nacti(soubor)

    assert nactena.nazev == "Testovací"
    assert len(nactena) == 2
    assert isinstance(nactena.najdi_polozku("K1"), Kniha)
    assert nactena.najdi_ctenare("A1").email == "jana@example.com"
    assert not nactena.je_dostupna("C1")
    assert nactena.vypujcky[0].datum_do == date(2026, 11, 8)


def test_json_je_citelny_s_ceskymi_znaky(tmp_path):
    k = Knihovna("Knihovna")
    k.pridej_polozku(Kniha("K1", "Válka s mloky", 1936, "Karel Čapek", 304))
    soubor = tmp_path / "k.json"
    uloz(k, soubor)
    assert "Válka s mloky" in soubor.read_text(encoding="utf-8")
