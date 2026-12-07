
import heapq

start = (0, 0)
goal = (9, 9)

walls = {
    (0, 4), (1, 2), (1, 6), (1, 7),
    (2, 3), (2, 6), (2, 7), (2, 9),
    (3, 1), (3, 4), (3, 8), (3, 9),
    (4, 1), (4, 2),
    (5, 1), (5, 4), (5, 5), (5, 6), (5, 8), (5, 9),
    (6, 0), (6, 3), (6, 4), (6, 5),
    (7, 1), (7, 2), (7, 3),
    (8, 3),
    (9, 0), (9, 2), (9, 3), (9, 4), (9, 8)
}

def heuristic(pos):
    return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

def a_star():
    queue = [(heuristic(start), 0, start)]
    cost = {start: 0}
    parent = {start: None}
    while queue:
        f, g, current = heapq.heappop(queue)
        if g != cost[current]:
            continue
        if current == goal:
            break

        row, col = current
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in moves:
            next_pos = (row + dr, col + dc)
            r, c = next_pos

            if not (0 <= r < 10 and 0 <= c < 10):
                continue
            if next_pos in walls:
                continue
            new_cost = g + 1
            if next_pos not in cost or new_cost < cost[next_pos]:
                cost[next_pos] = new_cost
                parent[next_pos] = current
                f_value = new_cost + heuristic(next_pos)
                heapq.heappush(queue, (f_value, new_cost, next_pos))
    if goal not in parent:
        print("No path found")
        return

    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()

    print("Path:", path)
    print("Path cost:", cost[goal])

a_star()
