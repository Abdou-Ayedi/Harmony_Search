import matplotlib.pyplot as plt
from harmony_search_ras import HarmonySearch
from fitness_Ras import rastrigin_function

bounds = [(-5.12, 5.12)] * 5

hs = HarmonySearch(
    fitness_func=rastrigin_function,
    bounds=bounds,
    hms=20,
    hmcr=0.95,
    par=0.4,
    bw=0.05,
    max_iter=2000
)

best_solution, best_fitness, history = hs.run()

print("Best solution:", best_solution)
print("Best fitness:", best_fitness)

plt.plot(history)
plt.xlabel("Iteration")
plt.ylabel("Best Fitness")
plt.title("Harmony Search on Rastrigin Function")
plt.show()
