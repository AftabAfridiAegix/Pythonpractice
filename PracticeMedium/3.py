
import heapq

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
def h(s):
    return sum(s[i] != 0 and s[i] != goal[i]
               for i in range(9))

def moves(s):
    result = []
    i = s.index(0)
    r, c = i // 3, i % 3
    for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            a = list(s)
            a[i], a[j] = a[j], a[i]
            result.append(tuple(a))

    return result

def solve(start):
    q = [(h(start), start, [start])]
    visited = set()

    while q:
        _, s, path = heapq.heappop(q)

        if s == goal:
            return path

        if s in visited:
            continue
        visited.add(s)

        for n in moves(s):
            if n not in visited:
                heapq.heappush(q, (h(n), n, path + [n]))

    return None

start = tuple(map(int, input("Enter 9 numbers: ").split()))

if len(start) != 9 or set(start) != set(range(9)):
    print("Invalid input!")
else:
    path = solve(start)

    if path:
        for step, s in enumerate(path):
            print("Step", step, "h =", h(s))
            for i in range(0, 9, 3):
                print(*("_" if x == 0 else x for x in s[i:i+3]))
            print()
        print("Total moves:", len(path) - 1)
    else:
        print("No solution!")
