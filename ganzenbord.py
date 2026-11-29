# GANZENBORD
#
# Wat heb ik gemaakt:
# - 2 spelers die om de beurt gooien of stoppen
# - als je over het laatste vakje heen gaat loop je terug
# - een geluksvakje (je mag je worp nog een keer lopen)
# - Marathon: je kiest zelf hoeveel vakjes het bord heeft
# - Double trouble: je gooit met 2 dobbelstenen. Gooi je dubbel, dan lig je eruit
#   en wint de ander.

import random


# loopt een aantal stappen en kijkt of je niet te ver bent gegaan
def lopen(plek, stappen, laatste):
    plek = plek + stappen
    if plek > laatste:
        te_veel = plek - laatste
        plek = laatste - te_veel
        print("Te ver! Je loopt", te_veel, "terug.")
    return plek


print("========== GANZENBORD ==========")
print()

speler1 = input("Naam speler 1: ")
speler2 = input("Naam speler 2: ")

# Marathon: hoe groot is het bord?
laatste = input("Hoeveel vakjes moet het bord hebben? (minimaal 20): ")
while not laatste.isdigit() or int(laatste) < 20:
    print("Dat gaat niet, het moet een getal van 20 of meer zijn.")
    laatste = input("Hoeveel vakjes moet het bord hebben? (minimaal 20): ")
laatste = int(laatste)

geluk = random.randint(3, laatste - 3)

print()
print("Het bord heeft", laatste, "vakjes.")
print("Op vakje", geluk, "ligt het geluksvakje.")
print("Pas op: als je dubbel gooit lig je eruit!")

plek1 = 0
plek2 = 0
beurt = 1
spel_bezig = True

while spel_bezig:
    if beurt == 1:
        naam = speler1
        tegenstander = speler2
        plek = plek1
    else:
        naam = speler2
        tegenstander = speler1
        plek = plek2

    print()
    print(">>", speler1, "op vakje", plek1, "|", speler2, "op vakje", plek2)
    keuze = input(naam + " is aan de beurt (g = gooien, stop = opgeven): ")
    while keuze != "g" and keuze != "gooi" and keuze != "stop":
        print("Verkeerde invoer, probeer opnieuw.")
        keuze = input(naam + " is aan de beurt (g = gooien, stop = opgeven): ")

    if keuze == "stop":
        print(naam, "geeft het op.")
        print(tegenstander, "wint!")
        spel_bezig = False
    else:
        steen1 = random.randint(1, 6)
        steen2 = random.randint(1, 6)
        print(naam, "gooit een", steen1, "en een", steen2)

        if steen1 == steen2:
            print("DUBBEL! Double trouble,", naam, "ligt eruit.")
            print(tegenstander, "wint!")
            spel_bezig = False
        else:
            stappen = steen1 + steen2
            plek = lopen(plek, stappen, laatste)

            if plek == geluk:
                print("Geluksvakje! Nog een keer", stappen, "stappen.")
                plek = lopen(plek, stappen, laatste)

            print(naam, "staat nu op vakje", plek)

            if plek == laatste:
                print(naam, "is als eerste op vakje", laatste, "en wint!")
                spel_bezig = False

    # plek opslaan en de ander is aan de beurt
    if beurt == 1:
        plek1 = plek
        beurt = 2
    else:
        plek2 = plek
        beurt = 1

print()
print("Einde spel.")
