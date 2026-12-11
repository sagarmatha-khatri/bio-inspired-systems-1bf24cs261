import random

random.seed(42)

def fitness(x):
    return x*x - 4*x + 4

n = int(input("Enter grid size: "))
T = int(input("Enter iterations: "))

# Initialize cellular grid
grid = [[random.uniform(-10, 10) for _ in range(n)]
        for _ in range(n)]

best = min(
    (x for row in grid for x in row),
    key=fitness
)

for _ in range(T):

    # Separate grid for simultaneous updates
    new_grid = [[0.0]*n for _ in range(n)]

    for i in range(n):
        for j in range(n):

            neighbors = []

            # Moore neighborhood
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:

                    if di != 0 or dj != 0:

                        r = (i+di) % n
                        c = (j+dj) % n

                        neighbors.append(grid[r][c])

            # Find best neighboring cell
            local_best = min(neighbors, key=fitness)

            # Calculate neighborhood average
            average = sum(neighbors)/len(neighbors)

            # Select the best possible state
            candidates = [
                grid[i][j], local_best, average
            ]

            new_grid[i][j] = min(candidates, key=fitness)

    # Apply all state updates simultaneously
    grid = new_grid

    current = min(
        (x for row in grid for x in row),
        key=fitness
    )

    if fitness(current) < fitness(best):
        best = current

print("Total number of cells:", n*n)
print("Best solution:", format(best, ".6f"))
print("Minimum fitness:", format(fitness(best), ".6f"))
print("\nSagarmatha Khatri | 1BF24CS261\n")