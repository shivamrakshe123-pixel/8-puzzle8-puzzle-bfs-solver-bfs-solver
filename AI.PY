from collections import deque

class EightPuzzleSolver:
    
    def __init__(self, start_state):
        self.start = tuple(tuple(row) for row in start_state)
        self.goal = ((1,2,3),
                     (4,5,6),
                     (7,8,0))

    # Check goal state
    def is_goal(self, state):
        return state == self.goal

    # Generate neighbor states
    def get_neighbors(self, state):
        neighbors = []

        # Find blank space (0)
        for i in range(3):
            for j in range(3):
                if state[i][j] == 0:
                    x, y = i, j

        moves = [(x-1,y), (x+1,y), (x,y-1), (x,y+1)]

        for nx, ny in moves:
            if 0 <= nx < 3 and 0 <= ny < 3:
                new_state = [list(row) for row in state]
                new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
                neighbors.append(tuple(tuple(row) for row in new_state))

        return neighbors

    # BFS Algorithm
    def bfs(self):
        queue = deque([(self.start, [])])
        visited = set()

        while queue:
            state, path = queue.popleft()

            if state in visited:
                continue

            visited.add(state)

            if self.is_goal(state):
                return path + [state]

            for neighbor in self.get_neighbors(state):
                queue.append((neighbor, path + [state]))

        return None

    # Display state nicely
    def print_state(self, state):
        for row in state:
            print(row)
        print()

    # Solve function
    def solve(self):
        print("Initial State:")
        self.print_state(self.start)

        solution = self.bfs()

        if solution:
            print("Solved in", len(solution)-1, "moves\n")
            print("Solution Path:\n")

            for step in solution:
                self.print_state(step)
        else:
            print("No solution found")


# --------- MAIN PROGRAM ---------

if __name__ == "__main__":
    
    start_state = [
        [1,2,3],
        [4,0,6],
        [7,5,8]
    ]

    puzzle = EightPuzzleSolver(start_state)
    puzzle.solve()
