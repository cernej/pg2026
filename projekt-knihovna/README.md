# Knihovna – závěrečný projekt

Malá aplikace pro evidenci výpůjček v knihovně. Projekt na jednom místě
ukazuje témata celého kurzu: třídy, dědičnost, abstraktní třídy,
polymorfismus, zapouzdření (`@property`), dunder metody, kompozici
a agregaci, vlastní výjimky, práci se soubory (JSON), návrhový vzor
Factory a testy v pytestu.

## Struktura

```
projekt-knihovna/
├── knihovna/            # balíček s doménovými třídami
│   ├── polozky.py       # Polozka (ABC) → Kniha, Casopis, DVD + vytvor_polozku()
│   ├── ctenar.py        # Ctenar – @property s validací e-mailu
│   ├── vypujcka.py      # Vypujcka – termín vrácení, pokuta (datetime)
│   ├── knihovna.py      # Knihovna – katalog, čtenáři, výpůjčky, dunder metody
│   ├── vyjimky.py       # KnihovnaError a její potomci
│   └── uloziste.py      # uloz() / nacti() – JSON
├── tests/               # testy pro pytest
├── ukazkova_data.py     # pár knih, časopisů, DVD a čtenářů
├── demo.py              # skriptovaná ukázka pro přednášku
├── main.py              # interaktivní konzolové menu
└── kostra/              # stejný projekt s prázdnými metodami (TODO) pro psaní naživo
```

## Spuštění

Je potřeba Python 3.10 nebo novější.

```bash
pip install pytest

python demo.py           # projde všechny funkce krok po kroku
python main.py           # interaktivní menu, data ukládá do knihovna.json
python -m pytest -v      # spustí testy (25 testů)
```

## Psaní naživo s kostrou

Složka `kostra/` obsahuje stejné soubory, ale těla metod jsou nahrazená
`raise NotImplementedError`. Signatury, docstringy a testy zůstávají.

```bash
cd kostra
python -m pytest -q      # na začátku je skoro všechno červeně
```

Na přednášce postupně doplňujete metody a po každém kroku spustíte testy,
takže studenti vidí cyklus Red → Green z přednášky o TDD. Doporučené pořadí:

| Krok | Soubor | Co se ukazuje | Testy, které zezelenají |
|------|--------|---------------|-------------------------|
| 1 | `polozky.py` – `Kniha`, `Casopis`, `DVD` | dědičnost, `super()`, polymorfismus | `test_vypujcni_doba_podle_typu` |
| 2 | `polozky.py` – `__str__`, `__eq__`, `to_dict`, `vytvor_polozku` | dunder metody, Factory | zbytek `test_polozky.py` |
| 3 | `ctenar.py` | zapouzdření, `@property`, `ValueError` | `test_ctenar_*`, `test_email_*` |
| 4 | `vypujcka.py` | `datetime`, `timedelta`, třídní atribut | `test_termin_*`, `test_pokuta_*` |
| 5 | `knihovna.py` | kompozice, agregace, vlastní výjimky, `__len__`/`__iter__`/`__contains__` | `test_knihovna.py` |
| 6 | `uloziste.py` | `with open`, `json`, Factory při načítání | `test_uloziste.py` |

Když se něco zasekne, hotové řešení je v nadřazené složce.

## Nápady na rozšíření (domácí úkol)

- `StudentCtenar(Ctenar)` s jiným limitem výpůjček (přepsání třídního atributu)
- rezervace vypůjčené položky (fronta čtenářů)
- prodloužení výpůjčky, maximálně jednou
- ukládání do SQLite místo JSON (stačí vyměnit `uloziste.py`)
- grafické rozhraní v `tkinter`
