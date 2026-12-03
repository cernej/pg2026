"""Jednoduchá konzolová aplikace nad třídou Knihovna.

Spuštění:  python main.py
Data se ukládají do souboru knihovna.json vedle tohoto skriptu.
"""

from pathlib import Path

from knihovna import Ctenar, Knihovna, KnihovnaError
from knihovna.uloziste import nacti, uloz
from ukazkova_data import vytvor_ukazkovou_knihovnu

SOUBOR = Path(__file__).with_name("knihovna.json")

MENU = """
1) Katalog            5) Vrátit položku
2) Hledat             6) Výpůjčky po termínu
3) Nový čtenář        7) Uložit
4) Půjčit položku     0) Uložit a konec
"""


def nacti_knihovnu() -> Knihovna:
    try:
        return nacti(SOUBOR)
    except FileNotFoundError:
        print("Soubor s daty neexistuje, načítám ukázková data.")
        return vytvor_ukazkovou_knihovnu()


def vypis_katalog(k: Knihovna) -> None:
    for polozka in k:
        stav = "volná" if k.je_dostupna(polozka.kod) else "vypůjčená"
        print(f"  {polozka}  [{stav}]")


def main() -> None:
    k = nacti_knihovnu()
    print(k)

    while True:
        print(MENU)
        volba = input("Volba: ").strip()
        try:
            if volba == "1":
                vypis_katalog(k)
            elif volba == "2":
                for p in k.hledej(input("Hledaný text: ")):
                    print(" ", p)
            elif volba == "3":
                ctenar = Ctenar(input("Číslo průkazu: "), input("Jméno: "), input("E-mail: "))
                k.registruj_ctenare(ctenar)
                print("  Registrován:", ctenar)
            elif volba == "4":
                v = k.vypujc(input("Kód položky: "), input("Číslo průkazu: "))
                print("  Vypůjčeno:", v)
            elif volba == "5":
                pokuta = k.vrat(input("Kód položky: "))
                print(f"  Vráceno. Pokuta: {pokuta} Kč")
            elif volba == "6":
                po_terminu = k.po_terminu()
                if not po_terminu:
                    print("  Nic není po termínu.")
                for v in po_terminu:
                    print(" ", v)
            elif volba == "7":
                uloz(k, SOUBOR)
                print("  Uloženo.")
            elif volba == "0":
                uloz(k, SOUBOR)
                print("Uloženo, na shledanou!")
                break
            else:
                print("Neznámá volba.")
        except KnihovnaError as chyba:       # naše vlastní výjimky
            print("  Chyba:", chyba)
        except ValueError as chyba:          # např. neplatný e-mail
            print("  Neplatný vstup:", chyba)


if __name__ == "__main__":
    main()
