class WeatherLog:
    def __init__ (self, city):
        self._city = city
        self._temps = []

    def add (self, temp):
        self._temps.append(temp)

    def highest (self):
        highest = None
        for c in self._temps:
            if highest == None or c > highest:
                highest = c
        return highest

    def average (self):
        if len(self._temps) == 0:
            return 0
        total = 0
        for c in self._temps:
            total += c
        return total / len(self._temps)

    def days_below (self, limit):
        count = 0
        for c in self._temps:
            if c < limit:
                count += 1
        return count



    