from hive_ABC import HiveABC
from map import Map

my_map = Map()
my_map.add_path('A', 'B', 10)
my_map.add_path('B', 'C', 20)
my_map.add_path('C', 'D', 15)
my_map.add_path('D', 'A', 50)
my_map.add_path('A', 'C', 40)


hive = HiveABC(my_map, bee_number=5, abandonment_limit=2)

interactions = 20
print("Iniciando busca...")
for i in range(interactions):
    hive.run_cycle()
    if hive.best_global_cost < float('inf'):
        print(f"Iteração {i}: Custo {hive.best_global_cost} | Rota: {hive.best_global_solution}")

print("--- FIM ---")
print(f"Melhor rota: {hive.best_global_solution}")
print(f"Custo final: {hive.best_global_cost}")
