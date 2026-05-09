def BFS(graph, start, goal):
    visited = []
    queue = []
    
    visited.append(start)
    queue.append(start)
    
    while queue:
        node = queue.pop(0)
        if node == goal:
            print(node, "\nGoal found.")
            break
        else:
            print(node, end=" ")
            for nbn in graph[node]:
                if nbn not in visited:
                 queue.append(nbn)
                 visited.append(nbn)
                

def DFShelper(graph, node, visited):
    visited.append(node)
    print(node, end=" ")
    for nodes in graph[node]:
        if nodes not in visited:
            DFShelper(graph, nodes, visited)
            

def DFS(graph, start, goal):
     visited = []
     DFShelper(graph, start, visited)
     
    
def dls(graph, start, goal, visited, lim, dep):
    vis = visited
    if start == goal:
        print(start)
        print("Goal Reached.\n")
        return True
    
    if lim == dep:
        return False
    print(start, end=" ")
    
    vis.append(start)
    for nb in graph[start]:
        if nb not in vis:
            if dls(graph, nb, goal, vis, lim, dep + 1):
              return True
    
    return False        
   
def iddfs(graph, start, goal, max_depth):
    for limit in range(max_depth + 1):
        print(f"\nSearching with depth limit = {limit}")
        
        # IMPORTANT: reset visited every iteration
        if dls(graph, start, goal, [], limit, 0):
            return True
    
    return False    
    
             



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

if not dls(graph, 'A', 'I', [], 3, 0):
    print("Path not found.\n") 
    
iddfs(graph, 'A', 'I', 5)    