# POS (Verkooppunt) stelsel
# Hierdie program loop op die command line (CMD).
# Die gebruiker kan items bysit, dit kan die uitset verwyder en die lys met totaal sien.
# Al die items word in 'n lys gestoor.


# Hierdie funksie wys die kieslys vir die gebruiker.
# Dit druk die opsies uit sodat die gebruiker weet wat om te kies.
def wys_kieslys():
    print("")
    print("===== POS KIESLYS =====")
    print("1. Voeg 'n item by")
    print("2. Verwyder 'n item")
    print("3. Wys alle items en totaal")
    print("4. Stop die program")


# Hierdie funksie voeg 'n nuwe item by die lys.
# Dit vra vir die naam en die prys van die produk.
# Die naam en prys word saam in 'n klein lys gestoor en dan by die groot lys bygevoeg.
def voeg_item_by(items):
    naam = input("Voer die produk se naam in: ")

    # try en except is hier sodat die program nie crash as die gebruiker letters vir die prys tik nie
    try:
        prys = float(input("Voer die prys in (bv. 50): "))
    except ValueError:
        print("Ongeldige prys! Die item is nie bygevoeg nie.")
        return

    item = [naam, prys]
    items.append(item)
    print(naam + " is bygevoeg.")


# Hierdie funksie bereken die totaal van alle  items in die lys.
# Dit gebruik 'n for loop om deur elke item te gaan en die pryse bymekaar te tel.
# Die totaal word teruggegee aan die plek waar die funksie geroep is.
def bereken_totaal(items):
    totaal = 0
    for item in items:
        totaal = totaal + item[1]
    return totaal


# Hierdie funksie wys al die items met hul pryse en die totaal onderaan.
# As die lys leeg is, sê dit vir die gebruiker daar is niks om te wys nie.
def wys_items(items):
    if len(items) == 0:
        print("Daar is nog geen items nie.")
        return

    print("")
    for item in items:
        # ljust maak die naam 10 karakters wyd sodat die pryse onder mekaar staan
        print(item[0].ljust(10) + "R" + format(item[1], ".2f"))

    print("---------------")
    totaal = bereken_totaal(items)
    print("Totaal".ljust(10) + "R" + format(totaal, ".2f"))


# Hierdie funksie verwyder 'n item uit die lys.
# Eerste wys dit die items met nommers langs hulle.
# Dan vra dit vir die nommer van die item wat verwyder moet word.
def verwyder_item(items):
    if len(items) == 0:
        print("Daar is geen items om te verwyder nie.")
        return

    # Wys elke item met 'n nommer langs dit
    nommer = 1
    for item in items:
        print(str(nommer) + ". " + item[0] + "  R" + format(item[1], ".2f"))
        nommer = nommer + 1

    try:
        keuse = int(input("Watter nommer wil jy verwyder? "))
    except ValueError:
        print("Ongeldige nommer!")
        return

    # Kyk of die nommer in die lys is (die lys begin by 0, daarom keuse - 1)
    if keuse >= 1 and keuse <= len(items):
        verwyderde = items.pop(keuse - 1)
        print(verwyderde[0] + " is verwyder.")
    else:
        print("Daardie nommer bestaan nie.")


# Hierdie is die hoof funksie van die program.
# Dit maak die lys vir die items en gebruik 'n for loop met 'n sentinel veranderlike.
# Die sentinel veranderlike (aktief) is True terwyl die program loop.
# Wanneer die gebruiker 4 kies, word aktief False en die loop stop met break.
def hoof():
    items = []
    aktief = True

    print("Welkom by die POS stelsel!")

    # Die for loop loop tot 1000 keer, maar die sentinel stop dit baie vroeër
    for keer in range(1000):
        if aktief == False:
            break

        wys_kieslys()
        keuse = input("Kies 'n opsie (1-4): ")

        if keuse == "1":
            voeg_item_by(items)
        elif keuse == "2":
            verwyder_item(items)
        elif keuse == "3":
            wys_items(items)
        elif keuse == "4":
            print("Totsiens!")
            aktief = False
        else:
            print("Ongeldige keuse, probeer weer.")


# Hierdie reël begin die program wanneer jy die lêer oopmaak.
hoof()