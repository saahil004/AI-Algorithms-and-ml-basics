import random

def conflicts(state):
    tconflicts = 0
    for i in range(len(state)):
        for j in range(i + 1, len(state)):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
               tconflicts += 1
    return tconflicts            

def neighbours(state):
    n = []
    for i in range(len(state)):
        for j in range(len(state)):
            if state[i] != j:
                new_state = list(state)
                new_state[i] = j
                n.append(new_state)
    return n 

def hillclimbing(nq, maxit, maxr):
    for i in range(maxr):
        curr_state = list(random.randint(0, nq - 1) for _ in range(nq)) 
        curr_conf = conflicts(curr_state)
        for i in range(maxit):
          n = neighbours(curr_state)
          bconf = curr_conf
          bn = curr_state
          for neighb in n:
            nconf = conflicts(neighb)
            if nconf < bconf:
                bconf = nconf
                bn = neighb
                break
          if bconf >= curr_conf:
            break
          else:
            curr_conf = bconf
            curr_state = bn
          if curr_conf == 0:
              break  
    return curr_conf, curr_state

cc, cs = hillclimbing(8, 2000000, 20)
print("Current conflicts: ", cc, "\nState: ", cs)               