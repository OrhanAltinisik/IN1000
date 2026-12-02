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

    def set_rating (self, rating):
        if 11 > rating > 0:
            self._rating = rating
            return True
        return False

    def __str__ (self):
        if self.is_rated():
            return f"{self._name} ({self._year}) - {self._kind} - {self._rating}/10"
        else:
            return f"{self._name} ({self._year}) - {self._kind} - not rated"


class Watchlist:
    def __init__ (self, name):
        self._name = name
        self._titles = []

    def get_name (self):
        return self._name

    def add (self, title):
        self._titles.append(title)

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
        treff = []
        for t in self._titles:
            if t.get_kind() == kind:
                treff.append(t)
        return treff

    def __iter__ (self):
        for t in self._titles:
            yield t

    def best_rated(self):
        best = None
        for t in self._titles:
            if t.is_rated():
                if best == None or t.get_rating() > best.get_rating():
                    best = t
        return best
        
    def average_rating (self):
        total = 0
        count = 0
        for t in self._titles:
            if t.is_rated():
                total += t.get_rating()
                count += 1
        if count == 0:
            return 0
        return total / count
    
    def count_by_kind (self):
        kinds = {}
        for t in self._titles:
            kind = t.get_kind()
            if kind in kinds:
                kinds[kind] = kinds[kind] + 1
            else:
                kinds[kind] = 1
        return kinds

    def group_by_kind (self):
        kinds = {}
        for t in self._titles:
            kind = t.get_kind()
            if kind in kinds:
                kinds[kind].append(t)
            else:
                kinds[kind] = [t]
        return kinds

t1 = Title("Inception", 2010, "movie")
t2 = Title("Attack on Titan", 2013, "anime")
t3 = Title("Breaking Bad", 2008, "series")
t4 = Title("Death Note", 2006, "anime")

w = Watchlist("Weekend binge")
w.add(t1)
w.add(t2)
w.add(t3)
w.add(t4)

print(w.count_by_kind())

groups = w.group_by_kind()
for t in groups["anime"]:
    print(t.get_name())
print(len(groups["series"]))
print("documentary" in groups)