START = '123506478'
GOAL = '123456780'

def h(s):
    cnt = 0
    for i in range(9):
        if s[i] != '0' and s[i] != GOAL[i]:
            cnt += 1
    return cnt

def nxt(s):
    z = s.index('0')
    r, c = z//3, z%3
    res = []
    for x, y in [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]:
        if 0 <= x < 3 and 0 <= y < 3:
            t = list(s)
            k = x*3 + y
            t[z], t[k] = t[k], t[z]
            res.append(''.join(t))
    return res

def solve(s):
    q = [(h(s), 0, [s])]
    vis = set()
    while q:
        q.sort()
        f, g, path = q.pop(0)
        cur = path[-1]
        if cur == GOAL:
            return path
        if cur not in vis:
            vis.add(cur)
            for m in nxt(cur):
                if m not in vis:
                    q.append((g+1+h(m), g+1, path+[m]))
    return []

path = solve(START)
for s in path:
    for i in (0,3,6):
        print(' '.join(s[i:i+3]).replace('0','_'))
    print("h =", h(s))
    print()
print("Solved in", len(path)-1, "moves")
