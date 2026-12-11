import random

random.seed(42)

def fitness(x):
    return x*x

n = int(input("Enter number of wolves: "))
T = int(input("Enter iterations: "))

# Initialize wolf population
wolves = [random.uniform(-10, 10) for _ in range(n)]

best = min(wolves, key=fitness)

for t in range(T):

    # Identify alpha, beta and delta wolves
    wolves.sort(key=fitness)
    leaders = wolves[:3]

    # Decrease a from 2 to 0
    a = 2 * (1 - t/max(1, T-1))

    new_wolves = []

    for x in wolves:

        positions = []

        for leader in leaders:

            r1 = random.random()
            r2 = random.random()

            A = 2*a*r1 - a
            C = 2*r2

            # Distance from leader
            D = abs(C*leader - x)

            # Hunting equation
            X_new = leader - A*D

            positions.append(X_new)

        # Average position guided by three leaders
        x = sum(positions)/3

        # Boundary handling
        x = max(-10, min(10, x))

        new_wolves.append(x)

    wolves = new_wolves

    current = min(wolves, key=fitness)

    if fitness(current) < fitness(best):
        best = current

print("Best solution:", format(best, ".6e"))
print("Minimum fitness:", format(fitness(best), ".6e"))
print("\nSagarmatha Khatri | 1BF24CS261\n")