class Fridge:
    def __init__ (self, owner):
        self._owner = owner
        self._items = {}

    def buy (self, food, amount):
        if food in self._items:
            self._items[food] += amount
        else:
            self._items[food] = amount

    def has (self, food):
        return food in self._items

    def use(self, food, amount):
        if food not in self._items or self._items[food] < amount:
            return False
        self._items[food] -= amount
        if self._items[food] == 0:
            del self._items[food]
        return True

    def __len__ (self):
        return len(self._items)

    def running_low (self, limit):
        runninglow = []
        for item in self._items:
            if self._items[item] < limit:
                runninglow.append(item)
        return runninglow

        