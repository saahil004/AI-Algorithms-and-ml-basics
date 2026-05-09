import random

def build_tree():
    letters = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    random.shuffle(letters)

    tree = {}
    for i in range(26):
        left = 2 * i + 1 if 2 * i + 1 < 26 else None
        right = 2 * i + 2 if 2 * i + 2 < 26 else None

        tree[letters[i]] = {
            "left": letters[left] if left is not None else None,
            "right": letters[right] if right is not None else None,
            "cost_left": random.randint(1, 10),
            "cost_right": random.randint(1, 10)
        }

    return tree, letters[0]

def bfs(tree, start, goal):
    queue = [[start]]
    visited = []

    while queue:
        path = queue.pop(0)
        node = path[-1]

        if node == goal:
            print("BFS Path:", path)
            return

        if node not in visited:
            visited.append(node)

            if tree[node]["left"]:
                queue.append(path + [tree[node]["left"]])

            if tree[node]["right"]:
                queue.append(path + [tree[node]["right"]])

    print("BFS Path: Not Found")

def dfs(tree, start, goal):
    stack = [[start]]
    visited = []

    while stack:
        path = stack.pop()
        node = path[-1]

        if node == goal:
            print("DFS Path:", path)
            return

        if node not in visited:
            visited.append(node)

            if tree[node]["right"]:
                stack.append(path + [tree[node]["right"]])

            if tree[node]["left"]:
                stack.append(path + [tree[node]["left"]])

    print("DFS Path: Not Found")

def dls(tree, node, goal, limit, path):
    if node is None:
        return None

    if node == goal:
        return path

    if limit <= 0:
        return None

    left = dls(tree, tree[node]["left"], goal, limit - 1, path + [tree[node]["left"]] if tree[node]["left"] else path)
    if left:
        return left

    right = dls(tree, tree[node]["right"], goal, limit - 1, path + [tree[node]["right"]] if tree[node]["right"] else path)
    return right

def run_dls(tree, start, goal, limit):
    result = dls(tree, start, goal, limit, [start])
    if result:
        print("DLS Path:", result)
    else:
        print("DLS Path: Not Found")

def ids(tree, start, goal, max_depth):
    for depth in range(max_depth + 1):
        result = dls(tree, start, goal, depth, [start])
        if result:
            print("IDS Path:", result)
            return
    print("IDS Path: Not Found")

def ucs(tree, start, goal):
    pq = [[0, [start]]]
    visited = []

    while pq:
        pq.sort()
        cost, path = pq.pop(0)
        node = path[-1]

        if node == goal:
            print("UCS Path:", path)
            return

        if node not in visited:
            visited.append(node)

            if tree[node]["left"]:
                pq.append([cost + tree[node]["cost_left"], path + [tree[node]["left"]]])

            if tree[node]["right"]:
                pq.append([cost + tree[node]["cost_right"], path + [tree[node]["right"]]])

    print("UCS Path: Not Found")

tree, root = build_tree()
goal = "G"

bfs(tree, root, goal)
dfs(tree, root, goal)
run_dls(tree, root, goal, 3)
ids(tree, root, goal, 10)
ucs(tree, root, goal)