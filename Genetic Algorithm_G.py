import numpy as np


class GeneticAlgorithm:

    def __init__(
        self,
        fitness_func,
        bounds,
        pop_size=50,
        num_generations=100,
        crossover_rate=0.8,
        mutation_rate=0.1,
    ):
        self.fitness_func = fitness_func
        self.bounds = bounds
        self.pop_size = pop_size
        self.num_generations = num_generations
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate

    def _initialize_population(self):
        """3. Create Initial Population: Random values within bounds."""
        return np.random.uniform(
            self.bounds[0], self.bounds[1], size=(self.pop_size, 1)
        )

    def _evaluate_fitness(self, population):
        """4. Evaluate Fitness: Calculate objective value for each individual."""
        return np.array([self.fitness_func(ind[0]) for ind in population])

    def _selection(self, population, fitness_scores):
        """5. Selection: Tournament selection to choose parents."""
        selected = []
        tournament_size = 3
        for _ in range(self.pop_size):
            # Sample random indices for tournament
            idx = np.random.choice(self.pop_size, size=tournament_size)
            # Winner is the one with highest fitness
            winner_idx = idx[np.argmax(fitness_scores[idx])]
            selected.append(population[winner_idx])
        return np.array(selected)

    def _crossover(self, parent1, parent2):
        """6. Crossover: Arithmetic crossover between two parents."""
        if np.random.rand() < self.crossover_rate:
            alpha = np.random.rand()
            offspring1 = alpha * parent1 + (1 - alpha) * parent2
            offspring2 = (1 - alpha) * parent1 + alpha * parent2
            return offspring1, offspring2
        return parent1.copy(), parent2.copy()

    def _mutation(self, individual):
        """7. Mutation: Apply Gaussian perturbation to maintain diversity."""
        if np.random.rand() < self.mutation_rate:
            # Add Gaussian noise
            mutation_value = np.random.normal(0, 0.1)
            individual += mutation_value
            # Clip to stay within search bounds
            individual = np.clip(individual, self.bounds[0], self.bounds[1])
        return individual

    def run(self):
        """8. Iteration & 9. Output Best Solution."""
        population = self._initialize_population()
        best_overall_individual = None
        best_overall_fitness = -np.inf

        print(f"{'Gen':<6} | {'Best x':<10} | {'Max f(x)':<10}")
        print("-" * 32)

        for gen in range(1, self.num_generations + 1):
            fitness_scores = self._evaluate_fitness(population)

            # Track best solution in current generation
            current_best_idx = np.argmax(fitness_scores)
            current_best_fitness = fitness_scores[current_best_idx]
            current_best_ind = population[current_best_idx][0]

            # Update overall best (Elitism)
            if current_best_fitness > best_overall_fitness:
                best_overall_fitness = current_best_fitness
                best_overall_individual = current_best_ind

            # Print progress every 10 generations
            if gen % 10 == 0 or gen == 1:
                print(
                    f"{gen:<6} | {best_overall_individual:<10.6f} | {best_overall_fitness:<10.6f}"
                )

            # 5. Selection
            parents = self._selection(population, fitness_scores)

            # 6. Crossover & 7. Mutation
            next_population = []
            for i in range(0, self.pop_size, 2):
                p1, p2 = parents[i], parents[(i + 1) % self.pop_size]
                o1, o2 = self._crossover(p1, p2)
                o1 = self._mutation(o1)
                o2 = self._mutation(o2)
                next_population.extend([o1, o2])

            population = np.array(next_population)

        return best_overall_individual, best_overall_fitness


# --- 1. Define the Problem ---
def objective_function(x):
    return x * np.sin(10 * np.pi * x) + 2.0


# Execute the algorithm
if __name__ == "__main__":
    # --- 2. Initialize Parameters ---
    ga = GeneticAlgorithm(
        fitness_func=objective_function,
        bounds=(-1.0, 2.0),
        pop_size=60,
        num_generations=100,
        crossover_rate=0.85,
        mutation_rate=0.15,
    )

    best_x, max_val = ga.run()

    print("\n--- Optimization Complete ---")
    print(f"Optimal x found: {best_x:.6f}")
    print(f"Maximum f(x):   {max_val:.6f}")