class Title:
    def __init__ (self, name, year, kind):
        self._name = name
        self._year = year
        self._kind = kind
        self._rating = 0

    def get_name (self):
        return self._name

    def get_year (self):
        return self._year
    
    def get_kind (self):
        return self._kind

    def is_anime (self):
        return self._kind == "anime"

    def get_rating (self):
        return self._rating

    def is_rated (self):
        return self._rating > 0

    def set_rating (self, score):
        if 11 > score > 0:
            self._rating = score
            return True
        return False

    def __str__ (self):
        if self.is_rated():
            return f"{self._name} ({self._year}) - {self._kind} - {self._rating}/10"
        else:
            return f"{self._name} ({self._year}) - {self._kind} - not rated"
   
    def __eq__(self, annen):
        if annen is None:
            return False
        return self._name == annen._name and self._year == annen._year


class Watchlist:
    def __init__ (self, name):
        self._name = name
        self._titles = []

    def get_name (self):
        return self._name

    def __len__ (self):
        return len(self._titles)

    def print_all (self):
        print(self._name)
        for t in self._titles:
            print(t)

    def find (self, name):
        for t in self._titles:
            if t.get_name() == name:
                return t
        return None

    def all_of_kind (self, kind):
        resultat = []
        for t in self._titles:
            if t.get_kind() == kind:
                resultat.append(t)
        return resultat

    def __iter__ (self):
        for t in self._titles:
            yield t
    
    def best_rated (self):
        beste = None
        for t in self._titles:
            if t.is_rated():
                if beste == None or t.get_rating() > beste.get_rating():
                    beste = t
        return beste

    def average_rating (self):
        summen = 0
        c = 0
        for t in self._titles:
            if t.is_rated():
                summen += t.get_rating()
                c += 1
        if c == 0:
            return 0
        else:
            return summen/c

    def count_by_kind (self):
        kind = {}
        for t in self._titles:
            k = t.get_kind()
            if k in kind:
                kind[k] = kind[k] + 1
            else:
                kind[k] = 1
        return kind

    def group_by_kind (self):
        kind ={}
        for t in self._titles:
            k = t.get_kind()
            if k in kind:
                kind[k].append(t)
            else:
                kind[k] = [t]
        return kind

    def read_from_file (self, filename):
        with open(filename) as fil:
            for linje in fil:
                deler = linje.strip().split(";")
                ny = Title(deler[0], int(deler[1]), deler[2])
                if len(deler) == 4:
                    ny.set_rating(int(deler[3]))
                self.add(ny)

    def add(self, title):
        if title in self._titles:
            return False
        self._titles.append(title)
        return True


class BingeBox:
    def __init__(self, username):
        self._username = username
        self._lists = {}

    def new_list(self, name):
        if name in self._lists:
            return False
        self._lists[name] = Watchlist(name)
        return True

    def get_list(self, name):
        if name in self._lists:
            return self._lists[name]
        return None

    def add_title(self, list_name, title):
        wl = self.get_list(list_name)
        if wl == None:
            return False
        return wl.add(title)

    def total_titles(self):
        total = 0
        for wl in self._lists.values():
            total += len(wl)
        return total

    def find_everywhere(self, name):
        for wl in self._lists.values():
            t = wl.find(name)
            if t != None:
                return t
        return None

    def best_overall(self):
        beste = None
        for wl in self._lists.values():
            t = wl.best_rated()
            if t != None:
                if beste == None or t.get_rating() > beste.get_rating():
                    beste = t
        return beste

    def print_everything(self):
        print(f"BingeBox for {self._username}")
        for wl in self._lists.values():
            wl.print_all()