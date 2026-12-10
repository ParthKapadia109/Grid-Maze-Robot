from collections import deque

# Each string is one row of the maze.
# S = start, G = goal, # = wall, . = open square
MAZE = [
    "S.#....",
    "..#.#..",
    "....#.G",
    ".##....",
]

# Each move is written as (change in row, change in column).
# For example, (0, 1) keeps the same row and moves one column right.
MOVES = [
    (0, 1),   # Right
    (1, 0),   # Down
    (0, -1),  # Left
    (-1, 0),  # Up
]


def find_path(maze, start, goal):
    # A queue works like a waiting line. The first square added
    # is the first square checked. Start with just the starting square.
    queue = deque([start])

    # For each discovered square, remember where we came from.
    # The start has no previous square, so its parent is None.
    parent = {start: None}

    # Keep searching while there are squares waiting to be checked.
    while queue:
        row, column = queue.popleft()

        if (row, column) == goal:
            # We found the goal. Follow the parents backwards
            # to rebuild the path from the goal to the start.
            path = []
            cell = goal

            while cell is not None:
                path.append(cell)
                cell = parent[cell]

            # Turn goal-to-start into start-to-goal.
            path.reverse()
            return path

        # Try moving one square in each of the four directions.
        for row_change, column_change in MOVES:
            next_row = row + row_change
            next_column = column + column_change
            neighbor = (next_row, next_column)

            # Skip positions outside the maze.
            if not (0 <= next_row < len(maze) and 0 <= next_column < len(maze[0])):
                continue

            # Skip walls and squares already discovered.
            # A square in parent is either waiting in the queue
            # or has already been checked.
            if maze[next_row][next_column] == "#" or neighbor in parent:
                continue

            # Remember how we reached this square.
            parent[neighbor] = (row, column)

            # Add it to the back of the waiting line.
            queue.append(neighbor)

    # We checked every reachable square without reaching the goal.
    return None


def main():
    # Check that the maze has rows and that all rows are the same length.
    if not MAZE or not MAZE[0] or any(len(row) != len(MAZE[0]) for row in MAZE):
        print("Use a maze with equal-length, nonempty rows.")
        return

    if any(symbol not in "SG#." for row in MAZE for symbol in row):
        print("Use only S, G, # and . in the maze.")
        return

    starts = []
    goals = []

    # enumerate gives us the row or column number along with its value.
    for row, line in enumerate(MAZE):
        for column, symbol in enumerate(line):
            if symbol == "S":
                starts.append((row, column))
            elif symbol == "G":
                goals.append((row, column))

    if len(starts) != 1 or len(goals) != 1:
        print("Use exactly one S and one G.")
        return

    # Find the route between the two positions we collected.
    path = find_path(MAZE, starts[0], goals[0])

    if path is None:
        print("No route to the goal.")
        return

    # Make an editable copy because Python strings cannot be edited in place.
    display = [list(row) for row in MAZE]

    # path[1:-1] skips the first and last squares so S and G stay visible.
    for row, column in path[1:-1]:
        display[row][column] = "*"

    print("S = start, G = goal, # = wall, * = route")
    for row in display:
        print(" ".join(row))

    # A route with 11 squares takes 10 moves because we start on square 1.
    print(f"Shortest route: {len(path) - 1} moves")


# Start the program when you run this file in VS Code.
if __name__ == "__main__":
    main()