from cviceni4_jaccard import jaccardova_vzdalenost_mnozin
import sys
import time
import datetime
import random

symboly = ['🍒', '🍋', '🍊', '🍇', '🔔', '💎', '7️⃣']
nasobky = {
    '🍒': 2,
    '🍋': 3,
    '🍊': 4,
    '🍇': 5,
    '🔔': 10,
    '💎': 100,
    '7️⃣': 1000
}

def vrat_symboly():
    vysledek = []
    for i in range(3):
        vysledek.append(random.choice(symboly))
    return vysledek

def hraci_automat():
    step = 0
    while True:
        step += 1
        vysledek = vrat_symboly()
        print(vysledek)
        if len(set(vysledek)) == 1:
            print(f"Vyhra v {step} kole")
            break

def hraci_automat2(sazka):
    vysledek = []
    for i in range(3):
        vysledek.append(random.choice(symboly))
    if len(set(vysledek)) == 1:
        return sazka * nasobky[vysledek[0]]
    else:
        return 0


if __name__ == "__main__":

    budget = 100
    for i in range(100):
        if budget <= 0:
            print("Prohral jsi")
        budget -= 1
        budget += hraci_automat2(1)
    print(f"Tvuj zustatek po hre je {budget}")

    # a = {1, 2, 3, 4}
    # b = {3, 4, 5, 6}
    # jd = jaccardova_vzdalenost_mnozin(a, b)
    # print(jd)

    ts = time.time()
    print(vrat_symboly())
    print(f"Cas behu funkce hraci_automat: {(time.time() - ts)*1000} ms")

    # d = datetime.date.today()
    # print(d)
    # d += datetime.timedelta(days=7)
    # print(d.strftime("%d. %m. %Y"))

    # n = datetime.datetime.now()
    # print(n)
    # n += datetime.timedelta(seconds=3600)
    # print(n.strftime("%H:%M:%S %d. %m. %Y"))

    # if len(sys.argv) <= 1:
    #     print(f"Pouziti: {sys.argv[0]} nazev_souboru")
    #     sys.exit()
    # print(f"Provadim operace se souborem {sys.argv[1]}")