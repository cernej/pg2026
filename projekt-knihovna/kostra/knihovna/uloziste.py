"""Uložení a načtení knihovny do/z JSON souboru."""

import json
from datetime import date
from pathlib import Path

from .ctenar import Ctenar
from .knihovna import Knihovna
from .polozky import vytvor_polozku


def uloz(knihovna: Knihovna, cesta: str | Path) -> None:
    # TODO: doplnit na přednášce
    raise NotImplementedError


def nacti(cesta: str | Path) -> Knihovna:
    # TODO: doplnit na přednášce
    raise NotImplementedError
