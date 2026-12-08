
import heapq

maze = [
    ['S', '.', '.', '#', '.'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', 'G']
]

start = (0, 0)
goal = (4, 4)

def heuristic(position):
    row, col = position
    return abs(row - goal[0]) + abs(col - goal[1])

def get_neighbors(position):
    row, col = position
    neighbors = []

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if (0 <= new_row < len(maze)
            and 0 <= new_col < len(maze[0])
            and maze[new_row][new_col] != '#'):

            neighbors.append((new_row, new_col))

    return neighbors

def astar(start, goal):
    queue = [(heuristic(start), 0, start, [start])]
    best_cost = {start: 0}

    while queue:
        f, g, current, path = heapq.heappop(queue)

        if current == goal:
            return path

        if g > best_cost[current]:
            continue

        for neighbor in get_neighbors(current):
            new_cost = g + 1

            if neighbor not in best_cost or new_cost < best_cost[neighbor]:
                best_cost[neighbor] = new_cost
                new_f = new_cost + heuristic(neighbor)

                heapq.heappush(
                    queue,
                    (new_f, new_cost, neighbor, path + [neighbor])
                )

    return None

path = astar(start, goal)

if path:
    print("Path followed:")
    print(path)
    print("Total steps:", len(path) - 1)
else:
    print("No path found")
