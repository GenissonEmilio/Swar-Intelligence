import random

class Bee():
    def __init__(self, map_instance):
        self.map = map_instance
        self.current_path = []
        self.cost = float('inf')
        self.failed_attempts = 0

    def explore_neighborhood(self):
        new_path = self._generate_neighbor(self.current_path)
        new_cost = self.map.calculate_total_cost(new_path)

        if new_cost < self.cost:
            self.current_path = new_path
            self.cost = new_cost
            self.failed_attempts = 0
        else:
            self.failed_attempts += 1

    def become_scout(self):
        self.current_path = self._generate_random_path()
        self.cost = self.map.calculate_total_cost(self.current_path)
        self.failed_attempts = 0

    def _generate_neighbor(self, path):
        if not path or len(path) < 2:
            return path

        new_path = path[:]
        if len(new_path) < 2: return new_path

        i, j = random.sample(range(len(new_path)), 2)
        new_path[i], new_path[j] = new_path[j], new_path[i]
        return new_path

    def _generate_random_path(self):
        cities = list(self.map.conections.keys())
        random.shuffle(cities)
        return cities
