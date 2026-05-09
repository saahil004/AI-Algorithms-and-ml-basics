import heapq

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('E', 1), ('F', 3)],
    'D': [('G', 7)],
    'E': [('G', 2)],
    'F': [('G', 1)],
    'G': []
}

import heapq

def ucs(graph, start, goal):
     heap = [(0, [start])]
     best = {}
     
     while heap:
         cost, path = heapq.heappop(heap)
         curr = path[-1]
         
         if curr in best and best[curr] <= cost:
             continue
         
         best[curr] = cost
         
         if curr == goal:
             return cost, path
         
         for neigh, wt in graph[curr]:
             heapq.heappush(heap, (cost + wt, path + [neigh]))
             
     return float('inf'), Non
    
    
cost, path = ucs(graph, 'A', 'G')
if path:
    print("Path = ", path , "\nCost = ", cost)
else:
    print("No path")            
    
     