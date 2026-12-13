class Evidence:
    """Spravuje seznam pojištěných osob."""

    def __init__(self):
        self.pojisteni = []

    def pridej(self, pojisteny):
        """Přidá nového pojištěného do evidence."""
        self.pojisteni.append(pojisteny)

    def vypis_vsechny(self):
        """Vrátí seznam všech pojištěných osob."""
        return self.pojisteni.copy()

    def vyhledej(self, jmeno, prijmeni):
        """Vyhledá pojištěného podle jména a příjmení."""
        for pojisteny in self.pojisteni:
            if pojisteny.jmeno == jmeno and pojisteny.prijmeni == prijmeni:
                return pojisteny

        return None
