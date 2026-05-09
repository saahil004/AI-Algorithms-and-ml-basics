import math

tree = {
    'A' : ['B', 'C'],
    'B' : ['D', 'E'],
    'C' : ['F', 'G'],
    'D' : ['H', 'I'],
    'E' : ['J', 'K'],
    'F' : ['L', 'M'],
    'G' : ['N', 'O'],

    'H' : 3, 'I' : 5,
    'J' : 6, 'K' : 9,
    'L' : 1, 'M' : 2,
    'N' : 0, 'O' : -1,
}

node_type = {
    'A' : 'MAX',
    'B' : 'MIN', 'C' : 'MIN',
    'D' : 'MAX', 'E' : 'MAX', 'F' : 'MAX', 'G' : 'MAX'
}

values_cache = {}

def minimax(node):

    if isinstance(tree[node], int):
        values_cache[node] = tree[node]
        return tree[node]

    ismax = node_type[node] == 'MAX'

    children = tree[node]
    child_values = [minimax(c) for c in children]
    value = max(child_values) if ismax else min(child_values)

    values_cache[node] = value
    return value

def alphabeta(node, alpha, beta):

    if isinstance(tree[node], int):
        values_cache[node] = tree[node]
        return tree[node]

    ismax = node_type[node] == 'MAX'

    if ismax:
        value = -math.inf
        for child in tree[node]:
            value = max(value, alphabeta(child, alpha, beta))
            alpha = max(alpha, value)
            if alpha >= beta:
                break;
    else:
        value = math.inf
        for child in tree[node]:
            value = min(value, alphabeta(child, alpha, beta))
            beta = min(value, beta)
            if alpha >= beta:
                break;
    values_cache[node] = value
    return value

print("Alpha beta pruning at A: ", alphabeta('A', -math.inf, math.inf))
for key, val in values_cache.items():
    print("Node: ", key, "\nValue: ", val)