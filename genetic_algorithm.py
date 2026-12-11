import random

random.seed(42)

def fitness(chromosome):
    x = int(chromosome, 2)
    return -x*x + 10*x

n = int(input("Enter population size: "))
T = int(input("Enter generations: "))

pc = 0.8
pm = 0.05

# Initialize binary chromosomes
population = [format(random.randrange(16), '04b')
              for _ in range(n)]

best = max(population, key=fitness)

for _ in range(T):
    # Preserve the best chromosome
    new_population = [best]

    while len(new_population) < n:

        # Tournament selection
        p1 = max(random.sample(population, 2),
                 key=fitness)
        p2 = max(random.sample(population, 2),
                 key=fitness)

        # Single-point crossover
        child = p1

        if random.random() < pc:
            k = random.randint(1, 3)
            child = p1[:k] + p2[k:]

        # Bit-flip mutation
        child = ''.join(
            str(1 - int(b)) if random.random() < pm
            else b for b in child
        )

        new_population.append(child)

    population = new_population
    candidate = max(population, key=fitness)

    if fitness(candidate) > fitness(best):
        best = candidate

print("Best chromosome:", best)
print("Best value of x:", int(best, 2))
print("Maximum fitness:", fitness(best))
print("\nSagarmatha Khatri | 1BF24CS261\n")