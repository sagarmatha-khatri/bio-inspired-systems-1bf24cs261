
import random

random.seed(42)

def fitness(p):
    return p[0]**2 + p[1]**2

n = int(input("Enter number of particles: "))
T = int(input("Enter iterations: "))

w = 0.3
c1 = c2 = 2

x = [[random.uniform(-10, 10) for _ in range(2)]
     for _ in range(n)]

v = [[random.uniform(-1, 1) for _ in range(2)]
     for _ in range(n)]

pbest = [p[:] for p in x]
gbest = min(pbest, key=fitness)[:]

for _ in range(T):
    for i in range(n):
        for j in range(2):

            r1 = random.random()
            r2 = random.random()

            v[i][j] = (
                w * v[i][j]
                + c1 * r1 * (pbest[i][j] - x[i][j])
                + c2 * r2 * (gbest[j] - x[i][j])
            )

            x[i][j] = max(-10, min(10,
                                  x[i][j] + v[i][j]))

        if fitness(x[i]) < fitness(pbest[i]):
            pbest[i] = x[i][:]

    gbest = min(pbest, key=fitness)[:]

print("Best x:", format(gbest[0], ".6e"))
print("Best y:", format(gbest[1], ".6e"))
print("Minimum fitness:", format(fitness(gbest), ".6e"))
print("\nSagarmatha Khatri | 1BF24CS261\n")