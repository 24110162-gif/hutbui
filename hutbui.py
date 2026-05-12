#tran thien bao 24110162
import random
from collections import deque
a = []

for i in range(5):
    dong = []
    for j in range(5):
        dong.append(random.randint(0, 1))
    a.append(dong)

x = random.randint(0, 4)
y = random.randint(0, 4)

def inm():
    for i in range(5):
        for j in range(5):
            if i == x and j == y:
                print("M", end=" ")
            else:
                print(a[i][j], end=" ")
        print()
    print()

def kt():
    for i in range(5):
        for j in range(5):
            if a[i][j] == 1:
                return True
    return False

def loang():
    q = deque()
    q.append((x, y))
    dd = [[False] * 5 for _ in range(5)]
    truoc = [[None] * 5 for _ in range(5)]
    dd[x][y] = True
    while q:
        u, v = q.popleft()
        if a[u][v] == 1:
            break
        huong = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dx, dy in huong:
            nx = u + dx
            ny = v + dy
            if 0 <= nx < 5 and 0 <= ny < 5 and dd[nx][ny] == False:
                dd[nx][ny] = True
                truoc[nx][ny] = (u, v)
                q.append((nx, ny))
    duong = []
    while (u, v) != (x, y):
        duong.append((u, v))
        u, v = truoc[u][v]
    duong.reverse()
    return duong

print("Trang thai ban dau:\n")
inm()
buoc = 0

while kt():
    if a[x][y] == 1:
        print("Buoc", buoc, ": HUT BUI tai", (x, y))
        a[x][y] = 0
        inm()
        buoc += 1
    else:
        d = loang()
        if len(d) == 0:
            break
        x, y = d[0]
        print("Buoc", buoc, ": DI CHUYEN den", (x, y))
        inm()
        buoc += 1
print("DA HUT HET BUI")