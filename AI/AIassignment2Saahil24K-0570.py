maze = [
    ['S', 0, 0, 1, 0],
    [1, 0, 1, 0, 0],
    [0, 0, 0, 0, 'G'],
    [1, 1, 0, 1, 1]
]

def find_start_goal(maze):
    start = goal = None
    for r in range(len(maze)):
        for c in range(len(maze[0])):
            if maze[r][c] == 'S':
                start = (r, c)
            elif maze[r][c] == 'G':
                goal = (r, c)
    return start, goal

def valid_moves(maze, pos, visited):
    moves = []
    r, c = pos
    rows, cols = len(maze), len(maze[0])
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            if maze[nr][nc] != 1 and (nr, nc) not in visited:
                moves.append((nr, nc))
    return moves

def dls_maze(maze, pos, goal, visited, limit, depth=0):
    if pos == goal:
        print(pos)
        print("Goal Reached!\n")
        return True
    if depth == limit:
        return False
    print(pos, end=" ")
    visited.append(pos)
    for next_pos in valid_moves(maze, pos, visited):
        if dls_maze(maze, next_pos, goal, visited, limit, depth + 1):
            return True
    return False

def iddfs_maze(maze, start, goal, max_depth):
    for limit in range(max_depth + 1):
        print(f"\nSearching with depth limit = {limit}")
        if dls_maze(maze, start, goal, [], limit, 0):
            return True
    print("Goal not found.")
    return False

start, goal = find_start_goal(maze)

print("Depth-Limited DFS (limit = 10):")
dls_maze(maze, start, goal, [], 10)

print("\nIterative Deepening DFS (max_depth = 10):")
iddfs_maze(maze, start, goal, 10)
