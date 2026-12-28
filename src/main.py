from instance import load_instance
from instance import load_instance
from draw_routes import plot_top_solution

inst = load_instance("p4.2.j")
# Esempio con rotte vuote o parziali:
routes = [[] for _ in range(inst["m"])]
plot_top_solution(inst, routes, show_distances=True, save_path="outputs/p4_2_j.png")
