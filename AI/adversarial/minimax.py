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

def alphabeta(node, alpha, beta):
    if isinstance(tree[node], int):
        values_cache[node] = tree[node]
        return tree[node]

    ismax = node_type[node] == 'MAX'
    children = tree[node]

    if ismax:
        val = -math.inf
        for child in children:
            value = max(value, alphabeta(child, alpha, beta))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
    else:
        value = math.inf
        for child in children:
            value = min(value, alphabeta(child, alpha, beta))
            beta = min(value, beta)
            if alpha >= beta:
                break
    values_cache[node] = value
    return value


def minimax(node):
    if isinstance(tree[node], int):
        values_cache[node] = tree[node]
        return tree[node]

    ismax = node_type[node] == 'MAX'
    children = tree[node]
    child_vals = [minimax(x) for x in children]
    value = max(child_vals) if ismax else min(child_vals)
    values_cache[node] = value
    return value

print("Minimax answer at A: ", minimax('A'))

