class Workout:
    """Class representing a single gym workout session."""
    def __init__(self, nazev_cviku, vaha, opakovani, serie, date):
        self.nazev_cviku = nazev_cviku
        self.vaha = vaha
        self.opakovani = opakovani
        self.serie = serie
        self.date = date

    def spocitej_objem(self):
        """Calculate the total volume of the exercise."""
        objem = self.vaha * self.opakovani * self.serie
        return objem 

class Meal:
    """Class representing a single meal or food item."""
    def __init__(self, nazev, bilkoviny, sacharidy, tuky, hmotnost, date):
        self.nazev = nazev
        self.hmotnost = hmotnost
        self.bilkoviny = bilkoviny
        self.tuky = tuky
        self.sacharidy = sacharidy
        self.date = date

    def spocitej_kalorie(self):
        """Calculate total calories based on macronutrients and weight."""
        kalorie = (self.bilkoviny * 4 + self.tuky * 9 + self.sacharidy * 4) * self.hmotnost / 100
        return kalorie

    def spocitej_bts(self):
        """Calculate absolute values of macronutrients based on the meal's weight."""
        bts = [self.bilkoviny, self.tuky, self.sacharidy]
        spoctene_bts = [(i * self.hmotnost / 100) for i in bts]
        return spoctene_bts

class User:
    """Class representing the user of the fitness tracker."""
    def __init__(self, jmeno, vaha, vyska):
        self.jmeno = jmeno
        self.vyska = vyska
        self.vaha = vaha

    def spocitej_bmi(self):
        """Calculate the Body Mass Index (BMI)."""
        bmi = self.vaha / (self.vyska / 100) ** 2
        return round (bmi, 1)




