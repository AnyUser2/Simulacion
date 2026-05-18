import random
from collections import Counter

states = ["Soleado", "Nublado", "Lluvioso"]

transition_matrix = {
    "Soleado": [0.6, 0.3, 0.1],
    "Nublado": [0.2, 0.5, 0.3],
    "Lluvioso": [0.1, 0.4, 0.5]
}

current_state = "Soleado"

num_simulations = 1000

results = []

for _ in range(num_simulations):
    probabilities = transition_matrix[current_state]

    next_state = random.choices(
        states,
        probabilities
    )[0]

    results.append(next_state)

    current_state = next_state

counter = Counter(results)

print("Resultados de la simulación:\n")

for state in states:
    frequency = counter[state]
    percentage = (frequency / num_simulations) * 100

    print(f"{state}: {frequency} veces ({percentage:.2f}%)")