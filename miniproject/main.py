#4a

class Person:
    def __init__ (self, navn, relasjon):
        self._navn = navn
        self._relasjon = relasjon

    def hent_navn (self):
        return self._navn

    def __str__ (self):
        return self._navn + " (" + self._relasjon + ")"

class Bilde:
    def __init__ (self, ramme, deltakere):
        self._ramme = ramme
        self._deltakere = deltakere
        self._hengt = False

    def hent_rammetype (self):
        return self._ramme

    def er_med (self, navn):
        for deltaker in self._deltakere:
            if deltaker.hent_navn() == navn:
                return True
        return False

    def opphengt (self):
        return self._hengt

    def heng_opp (self):
        self._hengt = True


#4b

class Vegg:
    def __init__ (self, antall_plasser):
        self._antall_plasser = antall_plasser
        self._fotoer = []

    def ledig_plass (self):
        return len(self._fotoer) < self._antall_plasser

    def sjekk_ramme (self, rammetype):
        if rammetype == "":
            return True
        for foto in self._fotoer:
            ramme = foto.hent_rammetype()
            if ramme != "" and ramme != rammetype:
                return False
        return True

    def plasser_bilder (self, kandidater):
        uten_plass = []
        for kandidat in kandidater:
            if self.ledig_plass() and self.sjekk_ramme(kandidat.hent_rammetype()):
                self._fotoer.append(kandidat)
                kandidat.heng_opp()
            else:
                uten_plass.append(kandidat)
        return uten_plass

