import random

def fit(x):
    return abs(x*x - 5*x + 6)

pop = [random.uniform(-10, 10) for i in range(20)]

for gen in range(1, 501):
    pop.sort(key=fit)
    best = pop[0]
    print("Gen", gen, "best x =", round(best, 4))
    if fit(best) < 0.001:
        break

    top = pop[:10]
    kids = []
    while len(kids) < 10:
        p1, p2 = random.sample(top, 2)
        kids.append((p1+p2)/2 + random.uniform(-0.1, 0.1))
    pop = top + kids

print("Solution: x =", round(best, 2))
