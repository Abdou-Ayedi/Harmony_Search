import random

# -----------------------------
# Problem Definition
# -----------------------------
values = [60, 100, 120, 80, 30]
weights = [10, 20, 30, 40, 10]
capacity = 50
num_items = len(values)

def fitness(solution):
    total_value = sum(values[i] * solution[i] for i in range(num_items))
    total_weight = sum(weights[i] * solution[i] for i in range(num_items))
    if total_weight > capacity:
        return 0  # penalty
    return total_value

# -----------------------------
# Harmony Search Parameters
# -----------------------------
HMS = 10
HMCR = 0.9
PAR = 0.3
max_iter = 200

# -----------------------------
# Initialize Harmony Memory
# -----------------------------
harmony_memory = []
for _ in range(HMS):
    harmony = [random.randint(0, 1) for _ in range(num_items)]
    harmony_memory.append(harmony)

# -----------------------------
# Harmony Search Algorithm
# -----------------------------
for _ in range(max_iter):
    new_harmony = []

    for i in range(num_items):
        if random.random() < HMCR:
            value = random.choice(harmony_memory)[i]
            if random.random() < PAR:
                value = 1 - value
        else:
            value = random.randint(0, 1)
        new_harmony.append(value)

    worst = min(harmony_memory, key=fitness)
    if fitness(new_harmony) > fitness(worst):
        harmony_memory.remove(worst)
        harmony_memory.append(new_harmony)

# -----------------------------
# Results
# -----------------------------
best_solution = max(harmony_memory, key=fitness)
print("Best solution:", best_solution)
print("Total value:", fitness(best_solution))
