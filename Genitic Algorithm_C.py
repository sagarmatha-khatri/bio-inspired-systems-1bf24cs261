import random

# --------------------------------------------------
# 1. Define the problem
# --------------------------------------------------

def fitness(x):
    """Objective function: maximize x^2"""
    return x ** 2


# --------------------------------------------------
# 2. Initialize GA parameters
# --------------------------------------------------

POPULATION_SIZE = 10
MUTATION_RATE = 0.01
CROSSOVER_RATE = 0.8
GENERATIONS = 20

CHROMOSOME_LENGTH = 5  # 5 bits can represent 0 to 31


# --------------------------------------------------
# 3. Create initial population
# --------------------------------------------------

def create_population():
    population = []

    for _ in range(POPULATION_SIZE):
        chromosome = [
            random.randint(0, 1)
            for _ in range(CHROMOSOME_LENGTH)
        ]
        population.append(chromosome)

    return population


# Convert binary chromosome to decimal value
def chromosome_to_integer(chromosome):
    binary_string = ''.join(map(str, chromosome))
    return int(binary_string, 2)


# --------------------------------------------------
# 4. Evaluate fitness
# --------------------------------------------------

def evaluate_population(population):
    evaluated = []

    for chromosome in population:
        x = chromosome_to_integer(chromosome)
        fit = fitness(x)
        evaluated.append((chromosome, x, fit))

    return evaluated


# --------------------------------------------------
# 5. Selection
# --------------------------------------------------

def selection(evaluated_population):
    """
    Roulette-wheel selection.
    Individuals with higher fitness have a
    higher probability of being selected.
    """

    chromosomes = [item[0] for item in evaluated_population]
    fitness_values = [item[2] for item in evaluated_population]

    return random.choices(
        chromosomes,
        weights=fitness_values,
        k=2
    )


# --------------------------------------------------
# 6. Crossover
# --------------------------------------------------

def crossover(parent1, parent2):
    """Single-point crossover."""

    if random.random() > CROSSOVER_RATE:
        return parent1[:], parent2[:]

    point = random.randint(1, CHROMOSOME_LENGTH - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2


# --------------------------------------------------
# 7. Mutation
# --------------------------------------------------

def mutate(chromosome):
    """Flip each bit with the mutation probability."""

    mutated = chromosome[:]

    for i in range(len(mutated)):
        if random.random() < MUTATION_RATE:
            mutated[i] = 1 - mutated[i]

    return mutated


# --------------------------------------------------
# 8. Genetic Algorithm
# --------------------------------------------------

def genetic_algorithm():

    # Create initial population
    population = create_population()

    best_solution = None
    best_fitness = float('-inf')

    for generation in range(GENERATIONS):

        # Evaluate fitness
        evaluated = evaluate_population(population)

        # Find best individual in current generation
        current_best = max(evaluated, key=lambda item: item[2])

        chromosome, x, fit = current_best

        # Update overall best solution
        if fit > best_fitness:
            best_fitness = fit
            best_solution = (x, fit)

        print(
            f"Generation {generation + 1:2d}: "
            f"x = {x:2d}, fitness = {fit}"
        )

        # Create next generation
        new_population = []

        while len(new_population) < POPULATION_SIZE:

            # Selection
            parent1, parent2 = selection(evaluated)

            # Crossover
            child1, child2 = crossover(parent1, parent2)

            # Mutation
            child1 = mutate(child1)
            child2 = mutate(child2)

            # Add children
            new_population.append(child1)

            if len(new_population) < POPULATION_SIZE:
                new_population.append(child2)

        population = new_population

    return best_solution


# --------------------------------------------------
# 9. Output the best solution
# --------------------------------------------------

if __name__ == "__main__":

    best_x, best_value = genetic_algorithm()

    print("\n-----------------------------")
    print("Best solution found:")
    print("x =", best_x)
    print("Maximum value =", best_value)
    print("-----------------------------")
