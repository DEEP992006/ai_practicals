g = {'A':['B','C'], 'B':['D','E'], 'C':['F'], 'D':[], 'E':['G'], 'F':['G'], 'G':[]}
h = {'A':6, 'B':4, 'C':2, 'D':5, 'E':3, 'F':1, 'G':0}

def greedy(src, dst):
    q = [[src]]
    vis = set()
    while q:
        q.sort(key=lambda p: h[p[-1]])
        path = q.pop(0)
        n = path[-1]
        print("Visit", n, "h =", h[n])
        if n == dst:
            return path
        if n not in vis:
            vis.add(n)
            for m in g[n]:
                if m not in vis:
                    q.append(path + [m])

print("Path:", greedy('A', 'G'))
