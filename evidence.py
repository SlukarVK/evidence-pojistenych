class Evidence:
    def __init__(self):
        self.pojisteni = []

    def pridej(self, pojisteny):
        self.pojisteni.append(pojisteny)

    def vypis_vsechny(self):
        return self.pojisteni

    def vyhledej(self, jmeno, prijmeni):
        for pojisteny in self.pojisteni:
            if pojisteny.jmeno == jmeno and pojisteny.prijmeni == prijmeni:
                return pojisteny

        return None