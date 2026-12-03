"""Ukázková data, aby bylo s čím pracovat hned po spuštění."""

from knihovna import DVD, Casopis, Ctenar, Kniha, Knihovna


def vytvor_ukazkovou_knihovnu() -> Knihovna:
    k = Knihovna("Fakultní knihovna")

    k.pridej_polozku(Kniha("K001", "Babička", 1855, "Božena Němcová", 288))
    k.pridej_polozku(Kniha("K002", "R.U.R.", 1920, "Karel Čapek", 112))
    k.pridej_polozku(Kniha("K003", "Válka s mloky", 1936, "Karel Čapek", 304))
    k.pridej_polozku(Kniha("K004", "Python Crash Course", 2023, "Eric Matthes", 552))
    k.pridej_polozku(Casopis("C001", "Vesmír", 2026, 11))
    k.pridej_polozku(Casopis("C002", "Computer", 2026, 12))
    k.pridej_polozku(DVD("D001", "Pelíšky", 1999, 115))
    k.pridej_polozku(DVD("D002", "Kolja", 1996, 105))

    k.registruj_ctenare(Ctenar("A100", "Jana Nováková", "jana@example.com"))
    k.registruj_ctenare(Ctenar("A101", "Petr Svoboda", "petr@example.com"))
    return k
