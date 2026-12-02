class Terning:
    def __init__ (self, sider):
        self.sider = sider
        self.verdi = 0

    def ugyldig_verdi (self):
        return self.verdi < 1 or self.verdi > self.sider
        
    def kast (self):
        self.verdi = int(input(f"Kast en d{self.sider}: "))
        while self.ugyldig_verdi():
            print(f"Ugyldig verdi - du må skrive et tall fra og med 1 til og med {self.sider}")
            self.verdi = int(input(f"Kast en d{self.sider}: "))

class Bonus:
    def __init__ (self, navn, verdi):
        self.navn = navn
        self.verdi = verdi
    def __str__ (self):
        if self.verdi >=0:
            return f"{self.navn}: +{self.verdi}"
        else:
            return f"{self.navn}: {self.verdi}"

class Bonuser:
    def __init__(self):
        self._bonuser = {}

    def legg_til(self, navn, verdi):
        if navn not in self._bonuser:
            self._bonuser[navn] = Bonus(navn, verdi)

    def __iter__ (self):
        for bonus in self._bonuser.values():
            yield bonus

    def __len__ (self):
        return len(self._bonuser)

    def total(self):
        summen = 0
        for bonus in self._bonuser.values():
            summen += bonus.verdi
        return summen
    
class Terninger:
    def __init__ (self, bonuser):
        self.bonuser = bonuser
        self._terninger = []

    def legg_til(self, tekst):
        deler = tekst.split("d")
        antall = int(deler[0])
        sider = int(deler[1])
        for i in range(antall):
            self._terninger.append(Terning(sider))

    def __iter__ (self):
        for terning in self._terninger:
            yield terning

    def __len__(self):
        return len(self._terninger)

    def resultat(self, med_bonuser):
        summen = 0
        for terning in self._terninger:
            summen += terning.verdi
        if med_bonuser:
            summen += self.bonuser.total()
        return summen






bonuser = Bonuser()
bonuser.legg_til("Flaks", 2)
bonuser.legg_til("Gode Forberedelser", 5)
bonuser.legg_til("Koffeinmangel", -3)

terninger = Terninger(bonuser)
terninger.legg_til("2d20")
terninger.legg_til("1d4")

print(len(terninger))    # 3

for t in terninger:
    t.kast()

print(terninger.resultat(False))
print(terninger.resultat(True))