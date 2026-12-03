"""Vlastní výjimky aplikace Knihovna.

Všechny dědí ze společného předka KnihovnaError, takže je lze
zachytit najednou:  except KnihovnaError as chyba: ...
"""


class KnihovnaError(Exception):
    """Společný předek všech chyb knihovny."""


class PolozkaNenalezena(KnihovnaError):
    """Položka s daným kódem v katalogu neexistuje."""


class CtenarNenalezen(KnihovnaError):
    """Čtenář s daným číslem průkazu není registrován."""


class PolozkaNedostupna(KnihovnaError):
    """Položka je právě vypůjčená."""


class LimitVypujcekPrekrocen(KnihovnaError):
    """Čtenář už má maximální povolený počet výpůjček."""


class VypujckaNenalezena(KnihovnaError):
    """Vracená položka není vypůjčená."""
