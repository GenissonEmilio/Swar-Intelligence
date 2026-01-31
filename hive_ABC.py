from bee import Bee


class HiveABC:
    def __init__(self, map, bee_number, abandonment_limit):
        self.map = map
        self.abandonment_limit = abandonment_limit
        self.population = [Bee(map) for _ in range(bee_number)]
        self.best_global_solution = None
        self.best_global_cost = float('inf')

    def run_cycle(self):
        for bee in self.population:
            bee.explore_neighborhood()

        self._send_observers()

        for bee in self.population:
            if bee.failed_attempts >= self.abandonment_limit:
                bee.become_scout()

        self._update_best_overall()

    def _send_observers(self):
        best_current_bee = min(self.population, key=lambda bee: bee.cost)

        for i in range(len(self.population) // 2):
            self.population[i].current_path= best_current_bee.current_path[:]

    def _update_best_overall(self):
        for bee in self.population:
            if bee.cost < self.best_global_cost:
                self.best_global_cost = bee.cost
                self.best_global_solution = bee.current_path[:]