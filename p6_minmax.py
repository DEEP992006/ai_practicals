sc = [3,5,2,9,12,5,23,23]

def minimax(d, i, mx):
    if d == 3:
        return sc[i]

    a = minimax(d+1, i*2, not mx)
    b = minimax(d+1, i*2+1, not mx)

    best = max(a,b) if mx else min(a,b)
    print("MAX" if mx else "MIN", "picks", best, "from", a, "and", b)
    return best

print("Best value for MAX:", minimax(0, 0, True))
