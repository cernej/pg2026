"""Hlavní třída Knihovna – spravuje katalog, čtenáře a výpůjčky."""

from datetime import date

from .ctenar import Ctenar
from .polozky import Polozka
from .vyjimky import (
    CtenarNenalezen,
    LimitVypujcekPrekrocen,
    PolozkaNedostupna,
    PolozkaNenalezena,
    VypujckaNenalezena,
)
from .vypujcka import Vypujcka


class Knihovna:
    def __init__(self, nazev: str):
        self.nazev = nazev
        self._polozky: dict[str, Polozka] = {}   # agregace: položky existují i bez knihovny
        self._ctenari: dict[str, Ctenar] = {}    # agregace
        self._vypujcky: list[Vypujcka] = []      # kompozice: výpůjčky vytváří a vlastní knihovna

    # ---------- katalog a čtenáři ----------

    def pridej_polozku(self, polozka: Polozka) -> None:
        if polozka.kod in self._polozky:
            raise ValueError(f"Položka s kódem {polozka.kod} už v katalogu je")
        self._polozky[polozka.kod] = polozka

    def registruj_ctenare(self, ctenar: Ctenar) -> None:
        if ctenar.cislo_prukazu in self._ctenari:
            raise ValueError(f"Průkaz {ctenar.cislo_prukazu} už je registrován")
        self._ctenari[ctenar.cislo_prukazu] = ctenar

    def najdi_polozku(self, kod: str) -> Polozka:
        if kod not in self._polozky:
            raise PolozkaNenalezena(f"Položka {kod} neexistuje")
        return self._polozky[kod]

    def najdi_ctenare(self, cislo_prukazu: str) -> Ctenar:
        if cislo_prukazu not in self._ctenari:
            raise CtenarNenalezen(f"Čtenář {cislo_prukazu} není registrován")
        return self._ctenari[cislo_prukazu]

    def hledej(self, text: str) -> list[Polozka]:
        text = text.lower()
        return [p for p in self if text in p.popis().lower()]

    @property
    def ctenari(self) -> tuple[Ctenar, ...]:
        return tuple(self._ctenari.values())

    @property
    def vypujcky(self) -> tuple[Vypujcka, ...]:
        return tuple(self._vypujcky)

    # ---------- výpůjčky ----------

    def je_dostupna(self, kod: str) -> bool:
        return all(v.polozka.kod != kod for v in self._vypujcky)

    def vypujcky_ctenare(self, ctenar: Ctenar) -> list[Vypujcka]:
        return [v for v in self._vypujcky if v.ctenar is ctenar]

    def vypujc(self, kod: str, cislo_prukazu: str, dnes: date | None = None) -> Vypujcka:
        dnes = dnes or date.today()
        polozka = self.najdi_polozku(kod)
        ctenar = self.najdi_ctenare(cislo_prukazu)

        if not self.je_dostupna(kod):
            raise PolozkaNedostupna(f"{polozka.nazev} je právě vypůjčená")
        if len(self.vypujcky_ctenare(ctenar)) >= ctenar.MAX_VYPUJCEK:
            raise LimitVypujcekPrekrocen(f"{ctenar.jmeno} má už {ctenar.MAX_VYPUJCEK} výpůjčky")

        vypujcka = Vypujcka(polozka, ctenar, dnes)
        self._vypujcky.append(vypujcka)
        return vypujcka

    def vrat(self, kod: str, dnes: date | None = None) -> int:
        """Vrátí položku a vrátí výši pokuty v Kč (0 = vráceno včas)."""
        dnes = dnes or date.today()
        for vypujcka in self._vypujcky:
            if vypujcka.polozka.kod == kod:
                self._vypujcky.remove(vypujcka)
                return vypujcka.pokuta(dnes)
        raise VypujckaNenalezena(f"Položka {kod} není vypůjčená")

    def po_terminu(self, dnes: date | None = None) -> list[Vypujcka]:
        dnes = dnes or date.today()
        return [v for v in self._vypujcky if v.je_po_terminu(dnes)]

    # ---------- dunder metody ----------

    def __len__(self) -> int:
        return len(self._polozky)

    def __iter__(self):
        return iter(self._polozky.values())

    def __contains__(self, kod: str) -> bool:
        return kod in self._polozky

    def __str__(self) -> str:
        return (f"Knihovna {self.nazev}: {len(self)} položek, "
                f"{len(self._ctenari)} čtenářů, {len(self._vypujcky)} výpůjček")
