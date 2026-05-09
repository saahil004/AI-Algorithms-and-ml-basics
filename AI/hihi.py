graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': ['H'],
    'E': [],
    'F': ['I'],
    'G': [],
    'H': [],
    'I': [],
}

def bfs(graph, start, goal):
    visited = [start]
    queue = [start]
    path = []
    
    while queue:
        curr = queue.pop(0)
        if curr == goal:
            path.append(curr)
            return path
        path.append(curr)
        for neigh in graph[curr]:
            if neigh not in visited:
                visited.append(neigh)
                queue.append(neigh)
    
    return None


def bfssp(graph, start, goal):
    queue = [(start, [start])]
    visited = set([start])
    
    while queue:
        curr, path = queue.pop(0)
        if curr == goal:
            return path
        for neigh in graph[curr]:
            if neigh not in visited:
                visited.add(neigh)
                queue.append((neigh, path + [neigh]))
    return None                    


def dfsIter(graph, start):
    visited = set([])
    stack = [start]
    
    while stack:
          node = stack.pop()
          if node not in visited:
            print(node, end=" ")
            visited.add(node)
          for neigh in reversed(graph[node]):
            if neigh not in visited:
                stack.append(neigh)
                
def dfs(graph, start, visited):
    print(start, end=" ")
    for neigh in graph[start]:
        if neigh not in visited:
            visited.add(neigh)
            dfs(graph, neigh, visited)    
    
def dls(graph, start, goal, depth, maxdepth, visited, path):
    if visited is None:
        visited = set([start])
    
    if path is None:
        path = [start]
        
    if depth > maxdepth:
        return None
    
    if start == goal:
        return path
    
    for neigh in graph[start]:
        if neigh not in visited:
            visited.add(neigh)
            path.append(neigh)
            res = dls(graph, neigh, goal, depth + 1, maxdepth, visited, path)
            if res is not None:
                return res
            path.pop()
    return None                    
    
def iddfs(graph, start, goal, maxdepth):
    for depth in range(maxdepth + 1):
        print(f"Searching with depth limit = {depth}")
        path = dls(graph, start, goal, 0, depth, None, None)
        if path is not None:
            return path
    return None





path = iddfs(graph, 'A', 'H', 3)  
print(path)          