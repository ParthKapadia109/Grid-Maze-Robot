# Grid Maze Robot

A beginner Python project that uses **breadth-first search (BFS)** to find a shortest route through a maze. The robot can move up, down, left, or right. Every move costs one step.

![BFS explores the maze in blue, then the robot follows the shortest route in green](maze-robot-bfs.gif)

## How it works

1. **Explore nearby squares first.** The program uses a queue to check squares one move away, then two moves away, and so on. It skips walls and squares it has already discovered.
2. **Remember the way.** The `parent` dictionary records the previous square each time the search discovers a new one.
3. **Build the route.** When the search reaches the goal, it follows those records back to the start, then reverses the list. Because all moves cost one step, the route uses the fewest moves possible.

In the GIF, the numbers in the blue squares show how many moves it takes to reach them. The green squares show the route the robot follows.

## Run in VS Code

Open the project folder, then select **Terminal → New Terminal**. Python 3 is the only requirement.

**Windows**

```powershell
py maze_robot.py
```

**macOS or Linux**

```bash
python3 maze_robot.py
```

## Expected output

```text
S = start, G = goal, # = wall, * = route
S * # . . . .
. * # . # . .
. * * * # . G
. # # * * * *
Shortest route: 10 moves
```

## Try it yourself

In `MAZE`, change the first row to `"S##...."` to block the square to the right of the start. Run the program and check which direction the route takes first. Then change the second row to `"#.#.#.."` to block the square below the start too. This time, the program prints `No route to the goal.`

## Project files

| File | Purpose |
| --- | --- |
| `maze_robot.py` | Finds and prints a shortest route through the maze |
| `maze-robot-bfs.gif` | Shows the search and the robot following the route |
