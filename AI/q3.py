start = ((7, 2, 4),
         (5, 0, 6),
         (8, 3, 1))

goal = ((0, 1, 2),
        (3, 4, 5),
        (6, 7, 8))

goal_positions = {}
for i in range(3):
    for j in range(3):
        goal_positions[goal[i][j]] = (i, j)

def manhattan(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            value = state[i][j]
            if value != 0:
                gi, gj = goal_positions[value]
                distance += abs(i - gi) + abs(j - gj)
    return distance

def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def generate_moves(state):
    moves = []
    x, y = find_blank(state)
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:
            temp = [list(row) for row in state]
            temp[x][y], temp[nx][ny] = temp[nx][ny], temp[x][y]
            moves.append(tuple(tuple(row) for row in temp))

    return moves

def astar(start, goal):
    open_list = [[manhattan(start), 0, start, [start]]]
    closed = []

    while open_list:
        open_list.sort()
        f, g, state, path = open_list.pop(0)

        if state == goal:
            print("Solved in", g, "moves")
            print("Final State:")
            for row in state:
                print(row)
            return

        if state not in closed:
            closed.append(state)

            for move in generate_moves(state):
                if move not in closed:
                    new_g = g + 1
                    new_f = new_g + manhattan(move)
                    open_list.append([new_f, new_g, move, path + [move]])

    print("No Solution")

astar(start, goal)