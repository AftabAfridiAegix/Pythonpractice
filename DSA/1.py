# Manhattan Distance estimates the number of horizontal and vertical moves required to reach a goal, 
#  without allowing diagonal movement.
def manhattan_distance(current, goal):
    return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

goal = (4, 4)
positions = [(0, 0), (1, 2), (2, 3), (3, 4), (4, 4)]

for pos in positions:
    result = manhattan_distance(pos, goal)
    print(f"Distance from {pos} to {goal} is: {result}")
 