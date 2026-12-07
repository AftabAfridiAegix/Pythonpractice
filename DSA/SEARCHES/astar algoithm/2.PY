
import heapq

goal = (1, 2, 
        3, 4,
        5, 6, 
        7, 8, 0)

def heuristic(state):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1
    return count

def get_neighbors(state):
    neighbors = []
    blank = state.index(0)
    row = blank // 3
    col = blank % 3
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        r = row + dr
        c = col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new_blank = r * 3 + c
            new_state = list(state)
            new_state[blank] = new_state[new_blank]
            new_state[new_blank] = 0
            neighbors.append(tuple(new_state))
    return neighbors

def a_star(start):
    queue = [(heuristic(start), 0, start)]
    cost = {start: 0}
    parent = {start: None}

    while queue:
        f, g, state = heapq.heappop(queue)

        if g != cost[state]:
            continue

        if state == goal:
            break

        for neighbor in get_neighbors(state):
            new_cost = g + 1

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                parent[neighbor] = state
                f_value = new_cost + heuristic(neighbor)
                heapq.heappush(queue, (f_value, new_cost, neighbor))

    if goal not in parent:
        print("No solution found")
        return

    path = []
    state = goal
    while state is not None:
        path.append(state)
        state = parent[state]
    path.reverse()

    for step, state in enumerate(path):
        print("Step:", step)
        for i in range(0, 9, 3):
            print(state[i:i + 3])
        print()

    print("Total moves:", len(path) - 1)

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
a_star(start)
