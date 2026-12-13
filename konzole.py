from pojisteny import Pojisteny

class Konzole:
    """Zajišťuje komunikaci s uživatelem prostřednictvím konzole."""
    def __init__(self, evidence):
        self.evidence = evidence

    def nacti_text(self, zprava):
        """Načte neprázdný text od uživatele."""
        while True:
            text = input(zprava).strip()

            if text:
                return text

            print("Pole nesmí být prázdné")

    def nacti_vek(self):
        """Načte a ověří věk pojištěného."""
        while True:
            try:
                vek = int(input("Zadejte věk: "))

                if vek > 0:
                    return vek

            except ValueError:
                pass

            print("Zadejte platný věk.")

    def pridej_pojisteneho(self):
        """Načte údaje a přidá nového pojištěného."""
        print("\nNový pojištěný")

        jmeno = self.nacti_text("Jméno: ")
        prijmeni = self.nacti_text("Příjmení: ")
        vek = self.nacti_vek()
        telefon =self.nacti_text("Telefon: ")

        osoba = Pojisteny(jmeno, prijmeni, vek, telefon)

        self.evidence.pridej(osoba)

        print("Pojistený byl uložen.\n")

    def vypis_vsechny(self):
        """Vypíše všechny pojištěné osoby."""
        print("\nSeznam pojištěných:\n")

        for osoba in self.evidence.vypis_vsechny():
            print(osoba)

    def vyhledej(self):
        """Vyhledá pojištěného podle jména a příjmení."""
        print("\nVyhledání")

        jmeno = self.nacti_text("Jméno: ")
        prijmeni = self.nacti_text("Příjmení: ")

        nalezeny = self.evidence.vyhledej(jmeno, prijmeni)

        if nalezeny:
            print("\nNalezený pojištěný:")
            print(nalezeny)
        else:
            print("Nikdo nebyl nalezen")

        print()