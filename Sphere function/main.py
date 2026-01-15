import matplotlib.pyplot as plt
from harmony_search import HarmonySearch
from fitness import sphere_function

bounds = [(-5.12, 5.12)] * 5

hs = HarmonySearch(
    fitness_func=sphere_function,
    bounds=bounds,
    hms=10,
    hmcr=0.9,
    par=0.3,
    bw=0.01,
    max_iter=500
)

best_solution, best_fitness, history = hs.run()

print("Best solution:", best_solution)
print("Best fitness:", best_fitness)

plt.plot(history)
plt.xlabel("Iteration")
plt.ylabel("Best Fitness")
plt.title("Harmony Search Convergence shpere_function")
plt.show()
