import random
import math

random.seed(42)

def fitness(x):
    return x*x

n = int(input("Enter number of nests: "))
T = int(input("Enter iterations: "))

pa = 0.25
alpha = 1
lam = 1.5

# Mantegna's standard deviation
sigma = (
    (math.gamma(1+lam) * math.sin(math.pi*lam/2))
    /
    (math.gamma((1+lam)/2) * lam * 2**((lam-1)/2))
)**(1/lam)

def levy_flight():
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    while v == 0:
        v = random.gauss(0, 1)

    return u / abs(v)**(1/lam)

# Initialize nests
nests = [random.uniform(-10, 10) for _ in range(n)]

best = min(nests, key=fitness)

for _ in range(T):

    # Generate a new solution using Levy flight
    x = random.choice(nests)
    candidate = x + alpha * levy_flight()

    candidate = max(-10, min(10, candidate))

    # Select a random host nest
    j = random.randrange(n)

    if fitness(candidate) < fitness(nests[j]):
        nests[j] = candidate

    # Rank nests according to fitness
    nests.sort(key=fitness)

    # Abandon the worst nests
    k = int(pa*n)

    for i in range(n-k, n):
        nests[i] = random.uniform(-10, 10)

    # Update best solution
    current = min(nests, key=fitness)

    if fitness(current) < fitness(best):
        best = current

print("Best solution:", format(best, ".6f"))
print("Minimum fitness:", format(fitness(best), ".6f"))
print("\nSagarmatha Khatri | 1BF24CS261\n")