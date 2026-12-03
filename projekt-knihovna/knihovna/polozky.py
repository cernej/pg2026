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
        return {
            "typ": type(self).__name__,
            "kod": self.kod,
            "nazev": self.nazev,
            "rok": self.rok,
        }

    def __str__(self) -> str:
        return f"[{self.kod}] {self.popis()}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}(kod={self.kod!r}, nazev={self.nazev!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, Polozka) and self.kod == other.kod

    def __hash__(self) -> int:
        return hash(self.kod)


class Kniha(Polozka):
    def __init__(self, kod: str, nazev: str, rok: int, autor: str, pocet_stran: int):
        super().__init__(kod, nazev, rok)
        self.autor = autor
        self.pocet_stran = pocet_stran

    def vypujcni_doba(self) -> int:
        return 30

    def popis(self) -> str:
        return (f"Kniha: {self.autor} – {self.nazev} "
                f"({self.rok}), {self.pocet_stran} stran")

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update(autor=self.autor, pocet_stran=self.pocet_stran)
        return data


class Casopis(Polozka):
    def __init__(self, kod: str, nazev: str, rok: int, cislo: int):
        super().__init__(kod, nazev, rok)
        self.cislo = cislo

    def vypujcni_doba(self) -> int:
        return 7

    def popis(self) -> str:
        return f"Časopis: {self.nazev} {self.cislo}/{self.rok}"

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update(cislo=self.cislo)
        return data


class DVD(Polozka):
    def __init__(self, kod: str, nazev: str, rok: int, delka_min: int):
        super().__init__(kod, nazev, rok)
        self.delka_min = delka_min

    def vypujcni_doba(self) -> int:
        return 14

    def popis(self) -> str:
        return f"DVD: {self.nazev} ({self.rok}), {self.delka_min} min"

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update(delka_min=self.delka_min)
        return data


# Návrhový vzor Factory (tovární funkce): podle hodnoty "typ"
# vytvoří instanci správné třídy. Volající nemusí znát konkrétní třídy.
TYPY_POLOZEK = {"Kniha": Kniha, "Casopis": Casopis, "DVD": DVD}


def vytvor_polozku(data: dict) -> Polozka:
    """Vytvoří položku ze slovníku (např. načteného z JSON)."""
    data = dict(data)  # kopie, ať neměníme původní slovník
    typ = data.pop("typ")
    if typ not in TYPY_POLOZEK:
        raise ValueError(f"Neznámý typ položky: {typ}")
    trida = TYPY_POLOZEK[typ]
    return trida(**data)
