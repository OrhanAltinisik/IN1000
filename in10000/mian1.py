class ExamResults:
    def __init__ (self, course):
        self._course = course
        self._scores = {}

    def add (self, name, points):
        if name in self._scores:
            self._scores[name] = points
        else:    
            self._scores[name] = points

    def get_points (self, name):
        if name in self._score:
            return self._scores[name]
        else:
            return None

    def best_student (self):
        best = None
        for s in self._scores:
            if best == None or s.get_scores() > best.get_scores():
                best = s
        return best

    def average (self):
        total = 0
        number = 0
        for s in self._scores.values:
            total = total + s
            number += 1
        if number == 0:
            return 0
        else:
            return total/number

    def passed (self, limit):
        passed = []
        for s in self._scores:
            if s >= limit:
                passed.append(s.self._scores)
        return passed