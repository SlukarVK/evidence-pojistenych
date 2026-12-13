class Pojisteny:
    """Reprezentuje pojištěnou osobu a uchovává její údaje."""
    def __init__(self, jmeno, prijmeni, vek, telefon):
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.vek = vek
        self.telefon = telefon

    def __str__(self):
        """Vrátí textovou reprezentaci pojištěného."""
        return (
            f"{self.jmeno} {self.prijmeni}, "
            f"věk: {self.vek}, "
            f"telefon: {self.telefon}"
        )
