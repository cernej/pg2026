"""Skriptovaná ukázka pro přednášku – projde všechny funkce krok po kroku.

Spuštění:  python demo.py
"""

from datetime import date

from knihovna import KnihovnaError
from knihovna.uloziste import nacti, uloz
from ukazkova_data import vytvor_ukazkovou_knihovnu


def nadpis(text: str) -> None:
    print(f"\n=== {text} ===")


def main() -> None:
    k = vytvor_ukazkovou_knihovnu()
    print(k)

    nadpis("1. Katalog (polymorfismus: každá položka se popíše jinak)")
    for polozka in k:                                   # __iter__
        print(f"  {polozka}  – půjčuje se na {polozka.vypujcni_doba()} dní")

    nadpis("2. Hledání")
    for polozka in k.hledej("čapek"):
        print("  nalezeno:", polozka)
    print("  Je K002 v katalogu?", "K002" in k)          # __contains__

    nadpis("3. Výpůjčky")
    v1 = k.vypujc("K002", "A100", dnes=date(2026, 11, 1))
    v2 = k.vypujc("C001", "A100", dnes=date(2026, 11, 1))
    v3 = k.vypujc("D001", "A101", dnes=date(2026, 11, 20))
    for v in (v1, v2, v3):
        print(" ", v)

    nadpis("4. Výjimky")
    pokusy = [
        ("K002", "A101"),   # už je vypůjčená
        ("X999", "A101"),   # neexistuje
        ("K001", "Z000"),   # neznámý čtenář
    ]
    for kod, prukaz in pokusy:
        try:
            k.vypujc(kod, prukaz)
        except KnihovnaError as chyba:
            print(f"  {type(chyba).__name__}: {chyba}")

    nadpis("5. Po termínu k 15. 12. 2026")
    dnes = date(2026, 12, 15)
    for v in k.po_terminu(dnes):
        print(f"  {v}  → {v.dni_po_terminu(dnes)} dní, pokuta {v.pokuta(dnes)} Kč")

    nadpis("6. Vrácení")
    pokuta = k.vrat("C001", dnes=dnes)
    print(f"  Vrácen časopis, pokuta {pokuta} Kč")
    print(" ", k)

    nadpis("7. Uložení a načtení (JSON)")
    uloz(k, "demo.json")
    k2 = nacti("demo.json")
    print("  Načteno:", k2)


if __name__ == "__main__":
    main()
