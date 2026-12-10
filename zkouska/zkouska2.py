import sys

def spocitej_statistiku(text):
    # text = "ahoj cau"
    # text.split(" ")

    if not text:
        return 0, 0, 0

    # pocet_radku = 0
    # pocet_slov = 0
    # pocet_znaku = len(text)

    # for line in text.split("\n"):
    #     pocet_radku += 1
    #     for word in line.split(" "):
    #         if word:
    #             pocet_slov += 1

    pocet_radku = len(text.split("\n"))
    pocet_slov = len(text.split(" ")) + pocet_radku - 1
    pocet_znaku = len(text)

    return pocet_radku, pocet_slov, pocet_znaku


def test_spocitej_statistiku():
    assert spocitej_statistiku("Ahoj svet\nToto je test.") == (2, 5, 23)
    assert spocitej_statistiku("") == (0, 0, 0)
    assert spocitej_statistiku("Jediny radek bez novych radku") == (1, 5, 29)
    assert spocitej_statistiku("Prvni radek\nDruhy radek\nTreti radek") == (3, 6, 35)


if __name__ == "__main__":
    try:

        vstupni_soubor = 'data.txt'
        vystupni_soubor = 'statistika.txt'

        # načtěte data ze vstupního souboru (jméno souboru je v proměnné `vstupni_soubor`)    
        with open(vstupni_soubor, "r") as f:
            obsah = f.read()
    
        pocet_radku, pocet_slov, pocet_znaku = spocitej_statistiku(obsah)

        # uložte výsledky do výstupního souboru (jméno souboru je v proměnné `vystupni_soubor`)
        # formát:
        # Pocet radku: X
        # Pocet slov: Y
        # Pocet znaku: Z
        with open(vystupni_soubor, "w") as f:
            f.write(f"Pocet radku: {pocet_radku}\n")
            f.write(f"Pocet slov: {pocet_slov}\n")
            f.write(f"Pocet znaku: {pocet_znaku}\n")

        # volitelne info pro uzivatele
        print("Statistika byla ulozena do souboru", vystupni_soubor)

    except FileNotFoundError:
        print("Vstupni soubor neexistuje")
    except Exception:
        print("Doslo k chybe pri praci se souborem")
