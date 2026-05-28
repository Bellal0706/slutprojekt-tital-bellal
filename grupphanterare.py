import json
import random
import os

FILENAME = "elever.json"

def ladda_elever():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def spara_elever(elever):
    with open(FILENAME, "w") as f:
        json.dump(elever, f, indent=4)

def lägg_till_elev(elever):
    namn = input("Namn: ")
    ålder = input("Ålder: ")
    kön = input("Kön (pojke/flicka/annat): ")
    elever.append({"namn": namn, "ålder": int(ålder), "kön": kön})
    spara_elever(elever)
    print(f"✅ {namn} har lagts till!\n")

def visa_elever(elever):
    if not elever:
        print("Inga elever inlagda.\n")
        return
    print("\n--- Alla elever ---")
    for i, e in enumerate(elever, 1):
        print(f"{i}. {e['namn']} | Ålder: {e['ålder']} | Kön: {e['kön']}")
    print()

def skapa_grupper(elever):
    if not elever:
        print("Inga elever att dela in.\n")
        return

    print(f"Det finns {len(elever)} elever.")
    antal_grupper = int(input("Hur många grupper vill du skapa? "))

    blandade = elever.copy()
    random.shuffle(blandade)

    grupper = [[] for _ in range(antal_grupper)]
    for i, elev in enumerate(blandade):
        grupper[i % antal_grupper].append(elev)

    print("\n--- Grupper ---")
    for i, grupp in enumerate(grupper, 1):
        print(f"\nGrupp {i}:")
        for e in grupp:
            print(f"  - {e['namn']} | Ålder: {e['ålder']} | Kön: {e['kön']}")
    print()

def ta_bort_elev(elever):
    visa_elever(elever)
    if not elever:
        return
    val = int(input("Ange nummer på elev att ta bort: ")) - 1
    borttagen = elever.pop(val)
    spara_elever(elever)
    print(f"✅ {borttagen['namn']} har tagits bort!\n")

def meny():
    elever = ladda_elever()

    while True:
        print("=== Grupphanterare ===")
        print("1. Lägg till elev")
        print("2. Visa alla elever")
        print("3. Skapa grupper")
        print("4. Ta bort elev")
        print("5. Avsluta")
        val = input("Välj: ")

        if val == "1":
            lägg_till_elev(elever)
        elif val == "2":
            visa_elever(elever)
        elif val == "3":
            skapa_grupper(elever)
        elif val == "4":
            ta_bort_elev(elever)
        elif val == "5":
            print("Hejdå!")
            break
        else:
            print("Ogiltigt val, försök igen.\n")

meny()