"""Položky katalogu: abstraktní třída Polozka a její potomci."""

from abc import ABC, abstractmethod


class Polozka(ABC):
    """Abstraktní předek všeho, co si lze v knihovně půjčit."""

    def __init__(self, kod: str, nazev: str, rok: int):
        self.kod = kod
        self.nazev = nazev
        self.rok = rok

    @abstractmethod
    def vypujcni_doba(self) -> int:
        """Počet dní, na které se položka půjčuje."""

    @abstractmethod
    def popis(self) -> str:
        """Krátký popis pro výpis v katalogu."""

    def to_dict(self) -> dict:
        """Převod na slovník (pro uložení do JSON)."""
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __str__(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __repr__(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __eq__(self, other) -> bool:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __hash__(self) -> int:
        # TODO: doplnit na přednášce
        raise NotImplementedError


class Kniha(Polozka):
    def __init__(self, kod: str, nazev: str, rok: int, autor: str, pocet_stran: int):
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def vypujcni_doba(self) -> int:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def popis(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def to_dict(self) -> dict:
        # TODO: doplnit na přednášce
        raise NotImplementedError


class Casopis(Polozka):
    def __init__(self, kod: str, nazev: str, rok: int, cislo: int):
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def vypujcni_doba(self) -> int:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def popis(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def to_dict(self) -> dict:
        # TODO: doplnit na přednášce
        raise NotImplementedError


class DVD(Polozka):
    def __init__(self, kod: str, nazev: str, rok: int, delka_min: int):
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def vypujcni_doba(self) -> int:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def popis(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def to_dict(self) -> dict:
        # TODO: doplnit na přednášce
        raise NotImplementedError


# Návrhový vzor Factory (tovární funkce): podle hodnoty "typ"
# vytvoří instanci správné třídy. Volající nemusí znát konkrétní třídy.
TYPY_POLOZEK = {"Kniha": Kniha, "Casopis": Casopis, "DVD": DVD}


def vytvor_polozku(data: dict) -> Polozka:
    """Vytvoří položku ze slovníku (např. načteného z JSON)."""
    # TODO: doplnit na přednášce
    raise NotImplementedError
