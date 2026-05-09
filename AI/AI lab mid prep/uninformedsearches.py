graph = {
    'S': ['A', 'B', 'C'],

    'A': ['D', 'E'],
    'B': ['F', 'G'],
    'C': ['H'],

    'D': ['I', 'J'],
    'E': ['K'],
    'F': ['L'],
    'G': ['M'],
    'H': ['N'],

    'I': ['O'],
    'J': ['P'],
    'K': ['Q'],
    'L': [],
    'M': [],
    'N': [],

    'O': ['GOAL'],
    'P': [],
    'Q': [],
    'GOAL': []
}

def dfs(graph, start, goal, visited, path):
    visited.append(start)
    path.append(start)

    if start == goal:
        return path
    
    for neigh in graph[start]:
        if neigh not in visited:
          ans = dfs(graph, neigh, goal, visited, path)
          if ans != None:
              return ans
    
    path.pop()
    return None        


def bfs(graph, start):
    visited = [start]
    queue = [start]
    while queue:
         curr = queue.pop(0)
         
         print(curr, end=" ")
         for neighbour in graph[curr]:
             if neighbour not in visited:
                 visited.append(neighbour)
                 queue.append(neighbour)

# bfs(graph, 'S') 
path = dfs(graph, 'S', 'P', [], [])      
print(path)          
         
         
                
    