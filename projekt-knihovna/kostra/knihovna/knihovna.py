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
        # TODO: doplnit na přednášce
        raise NotImplementedError

    # ---------- katalog a čtenáři ----------

    def pridej_polozku(self, polozka: Polozka) -> None:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def registruj_ctenare(self, ctenar: Ctenar) -> None:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def najdi_polozku(self, kod: str) -> Polozka:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def najdi_ctenare(self, cislo_prukazu: str) -> Ctenar:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def hledej(self, text: str) -> list[Polozka]:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    @property
    def ctenari(self) -> tuple[Ctenar, ...]:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    @property
    def vypujcky(self) -> tuple[Vypujcka, ...]:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    # ---------- výpůjčky ----------

    def je_dostupna(self, kod: str) -> bool:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def vypujcky_ctenare(self, ctenar: Ctenar) -> list[Vypujcka]:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def vypujc(self, kod: str, cislo_prukazu: str, dnes: date | None = None) -> Vypujcka:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def vrat(self, kod: str, dnes: date | None = None) -> int:
        """Vrátí položku a vrátí výši pokuty v Kč (0 = vráceno včas)."""
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def po_terminu(self, dnes: date | None = None) -> list[Vypujcka]:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    # ---------- dunder metody ----------

    def __len__(self) -> int:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __iter__(self):
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __contains__(self, kod: str) -> bool:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __str__(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError
