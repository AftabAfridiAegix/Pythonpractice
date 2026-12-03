# def manhattan_distance(current, goal):
#     """
#     Calculates the Manhattan distance between current position and goal position.
#     Formula: h(n) = |x1 - x2| + |y1 - y2|
#     """
#     return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

# # Parameters from the assignment
# goal = (4, 4)
# positions = [(0, 0), (1, 2), (2, 3), (3, 4), (4, 4)]

# # Header matching the assignment layout
# print(f"{'Position (x, y)':<18} | {'Calculation':<25} | {'h(n)':<4}")
# print("-" * 55)

# # Calculate and display the grid steps
# for pos in positions:
#     x1, y1 = pos
#     x2, y2 = goal
    
#     hn = manhattan_distance(pos, goal)
    
#     # Formats the calculation string step-by-step
#     calc_details = f"|{x2} - {x1}| + |{y2} - {y1}| = {abs(x2 - x1)} + {abs(y2 - y1)}"
    
#     # Prints perfectly aligned rows
#     print(f"{str(pos):<18} | {calc_details:<25} | {hn:<4}")


# import heapq

# class PuzzleState:
#     def __init__(self, board, g=0, parent=None, move=""):
#         self.board = board  # 2D tuple representing the 3x3 grid
#         self.g = g          # Number of steps taken so far
#         self.parent = parent
#         self.move = move
#         self.h = self.calculate_heuristic()

#     def calculate_heuristic(self):
#         """Calculates h(n) = number of misplaced tiles (excluding blank space '_')"""
#         goal = ((1, 2, 3), 
#                 (4, 5, 6), 
#                 (7, 8, '_'))
#         misplaced = 0
#         for i in range(3):
#             for j in range(3):
#                 if self.board[i][j] != '_' and self.board[i][j] != goal[i][j]:
#                     misplaced += 1
#         return misplaced

#     # Comparison operator for the priority queue (GBFS prioritizes lowest h(n))
#     def __lt__(self, other):
#         return self.h < other.h

#     def get_neighbors(self):
#         """Generates all valid next states from moving the blank space '_'"""
#         neighbors = []
#         # Find position of the blank tile
#         r, c = 0, 0
#         for i in range(3):
#             for j in range(3):
#                 if self.board[i][j] == '_':
#                     r, c = i, j

#         # Define possible movements (row_offset, col_offset, description)
#         moves = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]
        
#         for dr, dc, move_name in moves:
#             nr, nc = r + dr, c + dc
#             if 0 <= nr < 3 and 0 <= nc < 3:
#                 # Create a new mutable copy of the board to swap positions
#                 new_board = [list(row) for row in self.board]
#                 new_board[r][c], new_board[nr][nc] = new_board[nr][nc], new_board[r][c]
#                 neighbors.append(PuzzleState(tuple(tuple(row) for row in new_board), self.g + 1, self, move_name))
#         return neighbors

# def print_board(board):
#     """Helper function to format the 3x3 grid text output"""
#     for row in board:
#         print(" ".join(str(x) for x in row))
#     print()

# def greedy_best_first_search(initial_board):
#     start_state = PuzzleState(initial_board)
    
#     # Priority queue stores states evaluated by lowest heuristic value h(n)
#     open_list = []
#     heapq.heappush(open_list, start_state)
    
#     visited = set()
    
#     while open_list:
#         current_state = heapq.heappop(open_list)
        
#         # Goal reached
#         if current_state.h == 0:
#             # Reconstruct the sequence path
#             path = []
#             curr = current_state
#             while curr:
#                 path.append(curr)
#                 curr = curr.parent
#             return path[::-1] # Reverse path to get sequence from start to goal
            
#         visited.add(current_state.board)
        
#         for neighbor in current_state.get_neighbors():
#             if neighbor.board not in visited:
#                 heapq.heappush(open_list, neighbor)
                
#     return None

# # Problem parameters defined in the lab assignment sheet
# initial_state = ((1, 2, 3),
#                  (4, '_', 6),
#                  (7, 5, 8))

# # Run the search algorithm
# solution_path = greedy_best_first_search(initial_state)

# # Display the required assignment output format
# if solution_path:
#     print("--- SEQUENCE OF STATES FROM START TO GOAL ---")
#     for step, state in enumerate(solution_path):
#         if step == 0:
#             print(f"Initial State | h(n) = {state.h}")
#         else:
#             print(f"Step {step}: Move {state.move} | h(n) = {state.h}")
#         print_board(state.board)
        
#     print(f"Total number of steps in the solution: {len(solution_path) - 1}")
# else:
#     print("No solution found.")
import heapq

class PuzzleState:
    def __init__(self, board, g=0, parent=None, move=""):
        self.board = board
        self.g = g
        self.parent = parent
        self.move = move
        self.h = self.calculate_heuristic()

    def calculate_heuristic(self):
        goal = ((1, 2, 3), (4, 5, 6), (7, 8, '_'))
        misplaced = 0
        for i in range(3):
            for j in range(3):
                if self.board[i][j] != '_' and self.board[i][j] != goal[i][j]:
                    misplaced += 1
        return misplaced

    def __lt__(self, other):
        return self.h < other.h

    def get_neighbors(self):
        neighbors = []
        r, c = 0, 0
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == '_':
                    r, c = i, j

        moves = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]
        
        for dr, dc, move_name in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                new_board = [list(row) for row in self.board]
                new_board[r][c], new_board[nr][nc] = new_board[nr][nc], new_board[r][c]
                neighbors.append(PuzzleState(tuple(tuple(row) for row in new_board), self.g + 1, self, move_name))
        return neighbors

def print_board(board):
    for row in board:
        print(" ".join(str(x) for x in row))
    print()

def greedy_best_first_search(initial_board):
    start_state = PuzzleState(initial_board)
    open_list = []
    heapq.heappush(open_list, start_state)
    visited = set()
    
    while open_list:
        current_state = heapq.heappop(open_list)
        
        if current_state.h == 0:
            path = []
            curr = current_state
            while curr:
                path.append(curr)
                curr = curr.parent
            return path[::-1]
            
        visited.add(current_state.board)
        
        for neighbor in current_state.get_neighbors():
            if neighbor.board not in visited:
                heapq.heappush(open_list, neighbor)
                
    return None

initial_state = ((1, 2, 3), (4, '_', 6), (7, 5, 8))
solution_path = greedy_best_first_search(initial_state)

if solution_path:
    print("Sequence of states from start to goal:")
    print("-" * 38)
    for step, state in enumerate(solution_path):
        if step == 0:
            print(f"Initial State | h(n) = {state.h}")
        else:
            print(f"Step {step}: Move {state.move} | h(n) = {state.h}")
        print_board(state.board)
        
    print(f"Total number of steps in the solution: {len(solution_path) - 1}")
else:
    print("No solution found.")
