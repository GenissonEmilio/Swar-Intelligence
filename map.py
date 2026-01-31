class Map:
    def __init__(self):
        self.conections = {}

    def add_path(self, origin, destination, distance):
        if origin not in self.conections: self.conections[origin] = {}
        if destination not in self.conections[origin]: self.conections[destination] = {}
        self.conections[origin][destination] = distance
        self.conections[destination][origin] = distance

    def calculate_total_cost(self, path):
        if not path or len(path) < 2:
            return float('inf')

        cost = 0
        for i in range(len(path) - 1):
            current = path[i]
            next_node = path[i + 1]

            if next_node in self.conections.get(current, {}):
                cost += self.conections[current][next_node]
            else:
                return float('inf')
        return cost

