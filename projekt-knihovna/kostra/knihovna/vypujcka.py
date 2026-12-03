"""Výpůjčka – spojuje položku, čtenáře a datum."""

from datetime import date, timedelta

from .ctenar import Ctenar
from .polozky import Polozka


class Vypujcka:
    POKUTA_ZA_DEN = 5  # Kč za každý den po termínu

    def __init__(self, polozka: Polozka, ctenar: Ctenar, datum_od: date):
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def dni_po_terminu(self, dnes: date) -> int:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def je_po_terminu(self, dnes: date) -> bool:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def pokuta(self, dnes: date) -> int:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def to_dict(self) -> dict:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __str__(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError
