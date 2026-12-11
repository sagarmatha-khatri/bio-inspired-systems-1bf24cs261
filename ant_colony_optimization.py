import random

random.seed(42)

n = int(input("Enter number of cities: "))

cities = []

print("Enter city coordinates:")

for _ in range(n):
    x, y = map(float, input().split())
    cities.append((x, y))

ants = int(input("Enter number of ants: "))
T = int(input("Enter iterations: "))

alpha = 1
beta = 2
rho = 0.5
Q = 1

# Calculate distance matrix
D = [[0.0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        x1, y1 = cities[i]
        x2, y2 = cities[j]

        D[i][j] = ((x1-x2)**2 + (y1-y2)**2)**0.5

# Initialize pheromone matrix
tau = [[1.0] * n for _ in range(n)]

best_path = []
best_length = float('inf')

for _ in range(T):

    tours = []

    for _ in range(ants):

        path = [0]
        unvisited = list(range(1, n))

        while unvisited:
            i = path[-1]

            # Calculate selection weights
            weights = [
                tau[i][j]**alpha * (1/D[i][j])**beta
                for j in unvisited
            ]

            # Calculate probabilities
            probabilities = [
                w/sum(weights) for w in weights
            ]

            j = random.choices(
                unvisited, weights=probabilities, k=1
            )[0]

            path.append(j)
            unvisited.remove(j)

        # Return to starting city
        path.append(0)

        length = sum(
            D[path[k]][path[k+1]] for k in range(n)
        )

        tours.append((path, length))

        if length < best_length:
            best_length = length
            best_path = path[:]

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            tau[i][j] *= (1-rho)

    # Pheromone deposition
    for path, length in tours:
        for k in range(n):
            i, j = path[k], path[k+1]

            tau[i][j] += Q/length
            tau[j][i] += Q/length

print("Best path:", end=" ")
print(*[i+1 for i in best_path], sep=" -> ")
print("Minimum distance:", round(best_length, 4))
print("\nSagarmatha Khatri | 1BF24CS261\n")
