import heapq

graph = {
'S': [('A', 2), ('B', 5), ('C', 6)],

'A': [('D', 2), ('E', 4)],
'B': [('F', 6), ('G', 7)],
'C': [('H', 8)],

'D': [('I', 2), ('J', 3)],
'E': [('K', 5)],
'F': [('L', 9)],
'G': [('M', 10)],
'H': [('N', 11)],

'I': [('O', 2)],
'J': [('P', 4)],
'K': [('Q', 6)],
'L': [],
'M': [],
'N': [],

'O': [('GOAL', 1)],
'P': [],
'Q': [],
'GOAL': []
}

def beamSearch(graph, start, goal):
    beam = [(0, [start])]
    i = 1
    k = 2
    
    
    while beam:
        candidates = []
        
        for cost, path in beam:
            curr = path[-1]
            if curr == goal:
                return cost, path
            for neighbour, ecost in graph.get(curr, []):
                candidates.append((ecost + cost, path + [neighbour]))
            
        if i >= 3 and k != 5: # part of dynamically increasing k
            k += 1        
        
        print("Beam at level ", i , ": ", beam, "\nk = ", k)
        beam = heapq.nsmallest(k, candidates, key=lambda x: x[0])
        i += 1
        
    return None, float('inf') 

start = 'S'
goal = 'GOAL'
# k = 2
cost, path = beamSearch(graph, start, goal)

print("Path -> ", path)
print("Total cost: ", cost)