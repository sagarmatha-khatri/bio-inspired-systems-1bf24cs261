import random

random.seed(42)

head = "+-*0123456789"
tail = "0123456789"

# Gene expression
def expression(g):
    op, a, b = g
    a, b = int(a), int(b)

    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b

    return int(op)

# Fitness evaluation
def fitness(g):
    x = expression(g)
    return -x*x + 24*x

n = int(input("Enter population size: "))
T = int(input("Enter generations: "))

pc = 0.8
pm = 0.1

# Initialize genetic sequences
population = [
    random.choice(head) +
    random.choice(tail) +
    random.choice(tail)
    for _ in range(n)
]

best = max(population, key=fitness)

for _ in range(T):

    # Preserve best chromosome
    new_population = [best]

    while len(new_population) < n:

        # Tournament selection
        p1 = max(random.sample(population, 2),
                 key=fitness)
        p2 = max(random.sample(population, 2),
                 key=fitness)

        child = p1

        # Single-point crossover
        if random.random() < pc:
            k = random.randint(1, 2)
            child = p1[:k] + p2[k:]

        # Mutation
        child = list(child)

        for i in range(3):
            if random.random() < pm:
                child[i] = random.choice(
                    head if i == 0 else tail
                )

        new_population.append(''.join(child))

    population = new_population

    # Evaluate expressed solutions
    candidate = max(population, key=fitness)

    if fitness(candidate) > fitness(best):
        best = candidate

print("Best genetic sequence:", best)

if best[0] in '+-*':
    print("Expressed solution:",
          best[1] + best[0] + best[2])
else:
    print("Expressed solution:", best[0])

print("Best value of x:", expression(best))
print("Maximum fitness:", fitness(best))
print("\nSagarmatha Khatri | 1BF24CS261\n")
