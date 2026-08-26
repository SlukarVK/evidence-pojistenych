from pojisteny import Pojisteny

class Konzole:
    def __init__(self, evidence):
        self.evidence = evidence

    def nacti_text(self, zprava):
        while True:
            text = input(zprava).strip()

            if text:
                return text

            print("Pole nesmí být prázdné")

    def nacti_vek(self):
        while True:
            try:
                vek = int(input("Zadejte věk: "))

                if vek > 0:
                    return vek

            except ValueError:
                pass

            print("Zadejte platný věk.")

    def pridej_pojisteneho(self):
        print("\nNový pojištěný")

        jmeno = self.nacti_text("Jméno: ")
        prijmeni = self.nacti_text("Příjmení: ")
        vek = self.nacti_vek()
        telefon =self.nacti_text("Telefon: ")

        osoba = Pojisteny(jmeno, prijmeni, vek, telefon)

        self.evidence.pridej(osoba)

        print("Pojistený byl uložen.\n")

    def vypis_vsechny(self):
        print("\nSeznam pojištěných:\n")

        for osoba in self.evidence.vypis_vsechny():
            print(osoba)

    def vyhledej(self):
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
