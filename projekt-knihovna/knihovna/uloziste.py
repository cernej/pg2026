"""Uložení a načtení knihovny do/z JSON souboru."""

import json
from datetime import date
from pathlib import Path

from .ctenar import Ctenar
from .knihovna import Knihovna
from .polozky import vytvor_polozku


def uloz(knihovna: Knihovna, cesta: str | Path) -> None:
    data = {
        "nazev": knihovna.nazev,
        "polozky": [p.to_dict() for p in knihovna],
        "ctenari": [c.to_dict() for c in knihovna.ctenari],
        "vypujcky": [v.to_dict() for v in knihovna.vypujcky],
    }
    with open(cesta, "w", encoding="utf-8") as soubor:
        json.dump(data, soubor, ensure_ascii=False, indent=2)


def nacti(cesta: str | Path) -> Knihovna:
    with open(cesta, encoding="utf-8") as soubor:
        data = json.load(soubor)

    knihovna = Knihovna(data["nazev"])
    for p in data["polozky"]:
        knihovna.pridej_polozku(vytvor_polozku(p))   # Factory
    for c in data["ctenari"]:
        knihovna.registruj_ctenare(Ctenar(**c))
    for v in data["vypujcky"]:
        knihovna.vypujc(v["kod"], v["cislo_prukazu"], date.fromisoformat(v["datum_od"]))
    return knihovna
