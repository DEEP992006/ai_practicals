A, B, T = 4, 3, 2

def nxt(a, b):
    x = min(a, B-b)
    y = min(b, A-a)
    return [(A,b), (a,B), (0,b), (a,0), (a-x,b+x), (a+y,b-y)]

def solve(bfs):
    q = [[(0,0)]]
    vis = set()
    while q:
        path = q.pop(0) if bfs else q.pop()
        a, b = path[-1]
        if a == T:
            return path
        if (a,b) not in vis:
            vis.add((a,b))
            for s in nxt(a,b):
                if s not in vis:
                    q.append(path + [s])

print("BFS:", solve(True))
print("DFS:", solve(False))
