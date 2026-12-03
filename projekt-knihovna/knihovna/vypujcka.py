"""Výpůjčka – spojuje položku, čtenáře a datum."""

from datetime import date, timedelta

from .ctenar import Ctenar
from .polozky import Polozka


class Vypujcka:
    POKUTA_ZA_DEN = 5  # Kč za každý den po termínu

    def __init__(self, polozka: Polozka, ctenar: Ctenar, datum_od: date):
        self.polozka = polozka
        self.ctenar = ctenar
        self.datum_od = datum_od
        # Polymorfismus: každý typ položky vrací jinou výpůjční dobu
        self.datum_do = datum_od + timedelta(days=polozka.vypujcni_doba())

    def dni_po_terminu(self, dnes: date) -> int:
        return max(0, (dnes - self.datum_do).days)

    def je_po_terminu(self, dnes: date) -> bool:
        return self.dni_po_terminu(dnes) > 0

    def pokuta(self, dnes: date) -> int:
        return self.dni_po_terminu(dnes) * self.POKUTA_ZA_DEN

    def to_dict(self) -> dict:
        return {
            "kod": self.polozka.kod,
            "cislo_prukazu": self.ctenar.cislo_prukazu,
            "datum_od": self.datum_od.isoformat(),
        }

    def __str__(self) -> str:
        return (f"{self.polozka.nazev} → {self.ctenar.jmeno}, "
                f"vrátit do {self.datum_do:%d. %m. %Y}")
