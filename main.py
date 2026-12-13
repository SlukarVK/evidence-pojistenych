from evidence import Evidence
from konzole import Konzole

def hlavni_menu():
    """Spouští hlavní menu aplikace a řídí její běh."""

    evidence = Evidence()
    konzole = Konzole(evidence)

    while True:

        print("----------------------------")
        print("Evidence pojištěných")
        print("----------------------------")
        print("1 - Přidat pojištěného")
        print("2 - Vypsat všechny")
        print("3 - Vyhledat")
        print("4 - Konec")

        volba = input("Vyberte možnost: ").strip()

        if volba == "1":
            konzole.pridej_pojisteneho()

        elif volba == "2":
            konzole.vypis_vsechny()

        elif volba == "3":
            konzole.vyhledej()

        elif volba == "4":
            print("Program ukončen")
            break

        else:
            print("Neplatná volba.")

if __name__ == "__main__":
    hlavni_menu()
