import numpy as np

class HarmonySearch:
    def __init__(self, fitness_func, bounds, hms, hmcr, par, bw, max_iter):
        self.fitness_func = fitness_func
        self.bounds = bounds
        self.hms = hms
        self.hmcr = hmcr
        self.par = par
        self.bw = bw
        self.max_iter = max_iter
        self.dim = len(bounds)

        self.HM = []
        self.fitness = []

    def initialize(self):
        for _ in range(self.hms):
            harmony = np.array([
                np.random.uniform(low, high)
                for (low, high) in self.bounds
            ])
            self.HM.append(harmony)
            self.fitness.append(self.fitness_func(harmony))

    def improvise(self):
        new_harmony = np.zeros(self.dim)

        for i in range(self.dim):
            if np.random.rand() < self.hmcr:
                idx = np.random.randint(self.hms)
                new_harmony[i] = self.HM[idx][i]

                if np.random.rand() < self.par:
                    new_harmony[i] += np.random.uniform(-1, 1) * self.bw
            else:
                low, high = self.bounds[i]
                new_harmony[i] = np.random.uniform(low, high)

            # keep within bounds
            low, high = self.bounds[i]
            new_harmony[i] = np.clip(new_harmony[i], low, high)

        return new_harmony

    def update_memory(self, harmony):
        f = self.fitness_func(harmony)
        worst_idx = np.argmax(self.fitness)

        if f < self.fitness[worst_idx]:
            self.HM[worst_idx] = harmony
            self.fitness[worst_idx] = f

    def run(self):
        self.initialize()
        history = []

        for _ in range(self.max_iter):
            new_harmony = self.improvise()
            self.update_memory(new_harmony)
            history.append(min(self.fitness))

        best_idx = np.argmin(self.fitness)
        return self.HM[best_idx], self.fitness[best_idx], history
