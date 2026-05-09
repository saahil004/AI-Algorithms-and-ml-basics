import heapq
import random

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

def beamSearch(graph, start, goal, k):
    beam = [(0, [start])]
    i = 1
    
    while beam:
        candidates = []
        for cost, path in beam:
            currnode = path[-1]
            if currnode == goal:
                return cost, path
            for neighbour, ncost in graph.get(currnode, []):
                candidates.append((ncost + cost, path + [neighbour]))
        
        if i >= 3 and k < 5:
            k += 1
        print("Beam at ", i, "th iteration: ", beam)    
        beam = heapq.nsmallest(k, candidates, key=lambda x: x[0])
        i += 1
    
    return float('inf'), []

# cost, path = beamSearch(graph, 'S', 'GOAL', 2)
# print("Path -> ", path, "\nCost = ", cost)          

# solving nqueens using hillclimbing
def conflicts(state):
    nconf = 0
    for i in range(len(state)):
        for j in range(i + 1, len(state)):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                nconf += 1
             
    return nconf

def neighbours(state):
    n = len(state)
    nb = []
    for i in range(n):
        for j in range(n):
            if state[i] != j:
                nstate = list(state)
                nstate[i] = j
                nb.append(nstate)
    return nb                        

def hillclimbing(nq, maxitr, maxr):
    for _ in range(maxr):
        curr_state = [random.randint(0, nq - 1) for _ in range(nq)]
        curr_conf = conflicts(curr_state)
        for i in range(maxitr):
          n = neighbours(curr_state)
          b_state = curr_state
          b_conf = curr_conf
          
          for neigh in n:
            nconf = conflicts(neigh)  
            if nconf < curr_conf:
                b_state = neigh
                b_conf = nconf
                break
          if b_conf >= curr_conf:
              break # new state
          if curr_conf == 0:
              return curr_state, curr_conf
          curr_conf = b_conf
          curr_state = b_state
    
    return curr_state, curr_conf

cs, cc = hillclimbing(8, 100, 20)
print("State: ", cs, "\nConflicts: ", cc)      
            
        