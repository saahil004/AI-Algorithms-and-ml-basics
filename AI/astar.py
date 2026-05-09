import heapq

maze = [
    ['S', '1', '2', '#', '3'],
    ['1', '#', '2', '#', '#'],
    ['1', '2', '1', '2', '#'],
    ['#', '#', '1', '#', '#'],
    ['1', '1', '1', '2', 'T']
]

def heuristic(i, j, gx, gy):
    return abs(i - gx) + abs(j - gy)

def possiblemoves(maze, x, y):
    pm = []
    for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < len(maze) and 0 <= ny < len(maze[0]) and maze[nx][ny] != '#':
            pm.append((nx, ny))
    return pm

def get_cost(cell):
    if cell == 'S' or cell == 'T':
        return 0
    return int(cell)

def astar(maze, startx, starty, gx, gy):
    # Heap stores (f, g, path)
    heap = [(0, 0, [(startx, starty)])]
    best = {}

    while heap:
        f, g, path = heapq.heappop(heap)
        curri, currj = path[-1]

        if (curri, currj) == (gx, gy):
            return g, path

        if (curri, currj) in best and best[(curri, currj)] <= g:
            continue
        best[(curri, currj)] = g

        for nexti, nextj in possiblemoves(maze, curri, currj):
            new_g = g + get_cost(maze[nexti][nextj])
            new_f = new_g + heuristic(nexti, nextj, gx, gy)
            heapq.heappush(heap, (new_f, new_g, path + [(nexti, nextj)]))

cost, path = astar(maze, 0, 0, 4, 4)
print("cost =", cost)
print("path =", path)