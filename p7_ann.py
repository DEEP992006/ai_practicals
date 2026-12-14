X = [(0,0), (0,1), (1,0), (1,1)]

def out(w, a, b):
    return 1 if w[0]*a + w[1]*b + w[2] > 0 else 0

def train(y):
    w = [0,0,0]
    for ep in range(20):
        for (a,b), t in zip(X, y):
            e = t - out(w, a, b)
            w[0] += e*a
            w[1] += e*b
            w[2] += e
    return tuple(w)

AND = train([0,0,0,1])
OR = train([0,1,1,1])
NAND = train([1,1,1,0])

def xor(a, b):
    return out(AND, out(OR,a,b), out(NAND,a,b))

print("AND weights (w1, w2, b):", AND)
print("x1 x2 AND XOR")
for a, b in X:
    print(a, "", b, "", out(AND,a,b), " ", xor(a,b))
