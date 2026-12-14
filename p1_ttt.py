b = ['1','2','3','4','5','6','7','8','9']
w = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def show():
    print()
    for i in (0,3,6):
        print(b[i], '|', b[i+1], '|', b[i+2])
        if i < 6:
            print('--+---+--')

def win(p):
    for x,y,z in w:
        if b[x] == b[y] == b[z] == p:
            return True
    return False

p = 'X'
n = 0

while True:
    show()
    ch = input(f"Player {p}, choose 1-9: ")

    if ch not in b or ch in ('X','O'):
        print("Invalid move, try again")
        continue

    b[int(ch)-1] = p
    n += 1

    if win(p):
        show()
        print(p, "wins!")
        break

    if n == 9:
        show()
        print("Draw!")
        break

    p = 'O' if p == 'X' else 'X'
