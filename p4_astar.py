g = {'A':[('B',1),('C',4)], 'B':[('D',3),('E',2)], 'C':[('F',5)],
     'D':[], 'E':[('G',3)], 'F':[('G',2)], 'G':[]}
h = {'A':5, 'B':4, 'C':3, 'D':6, 'E':3, 'F':1, 'G':0}

def astar(src, dst):
    q = [(h[src], 0, [src])]
    vis = set()
    while q:
        q.sort()
        f, c, path = q.pop(0)
        n = path[-1]
        print("Visit", n, "g =", c, "h =", h[n], "f =", f)
        if n == dst:
            return path, c
        if n not in vis:
            vis.add(n)
            for m, w in g[n]:
                if m not in vis:
                    q.append((c+w+h[m], c+w, path+[m]))
    return None, None

path, cost = astar('A', 'G')
print("Path:", path)
print("Cost:", cost)
