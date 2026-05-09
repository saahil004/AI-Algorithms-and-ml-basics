import math

# board is a list of 9 cells, index:
# 0 | 1 | 2
# 3 | 4 | 5
# 6 | 7 | 8

def new_board():
    return [' '] * 9

def print_board(board):
    for i in range(3):
        print(board[i*3], '|', board[i*3+1], '|', board[i*3+2])
        if i < 2:
            print('---------')
    print()

# ─────────────────────────────────────────────
#  check winner — same idea as your leaf check
# ─────────────────────────────────────────────

WIN_COMBOS = [
    [0,1,2], [3,4,5], [6,7,8],   # rows
    [0,3,6], [1,4,7], [2,5,8],   # cols
    [0,4,8], [2,4,6]             # diagonals
]

def check_winner(board):
    for combo in WIN_COMBOS:
        a, b, c = combo
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]   # returns 'X' or 'O'
    return None

def is_full(board):
    return ' ' not in board

def get_empty_cells(board):
    return [i for i, cell in enumerate(board) if cell == ' ']

# ─────────────────────────────────────────────
#  score — replaces your leaf integer values
# ─────────────────────────────────────────────

def score(board):
    winner = check_winner(board)
    if winner == 'X':
        return 1     # X wins  → MAX is happy
    if winner == 'O':
        return -1    # O wins  → MIN is happy
    return 0         # draw

# ─────────────────────────────────────────────
#  alpha-beta — same structure as yours
# ─────────────────────────────────────────────

def alphabeta(board, is_x_turn, alpha, beta):

    # terminal check — same as your isinstance(tree[node], int)
    winner = check_winner(board)
    if winner or is_full(board):
        return score(board)

    empty = get_empty_cells(board)

    if is_x_turn:                        # MAX player (X)
        value = -math.inf
        for cell in empty:
            board[cell] = 'X'            # make move
            value = max(value, alphabeta(board, False, alpha, beta))
            board[cell] = ' '            # undo move
            alpha = max(alpha, value)
            if alpha >= beta:
                break                    # prune
        return value

    else:                                # MIN player (O)
        value = math.inf
        for cell in empty:
            board[cell] = 'O'            # make move
            value = min(value, alphabeta(board, True, alpha, beta))
            board[cell] = ' '            # undo move
            beta = min(beta, value)
            if alpha >= beta:
                break                    # prune
        return value

# ─────────────────────────────────────────────
#  best move — calls alphabeta for each move
#  and picks the one with the best score
# ─────────────────────────────────────────────

def best_move(board, is_x_turn):
    empty = get_empty_cells(board)
    best_val = -math.inf if is_x_turn else math.inf
    move = None

    for cell in empty:
        board[cell] = 'X' if is_x_turn else 'O'
        val = alphabeta(board, not is_x_turn, -math.inf, math.inf)
        board[cell] = ' '

        if is_x_turn and val > best_val:
            best_val = val
            move = cell
        if not is_x_turn and val < best_val:
            best_val = val
            move = cell

    return move

# ─────────────────────────────────────────────
#  play the game
# ─────────────────────────────────────────────

board = new_board()
is_x_turn = True       # X goes first

print("Starting board:")
print_board(board)

while True:
    current = 'X' if is_x_turn else 'O'
    move = best_move(board, is_x_turn)
    board[move] = current
    print(f"{current} plays at cell {move}:")
    print_board(board)

    winner = check_winner(board)
    if winner:
        print(f"{winner} wins!")
        break
    if is_full(board):
        print("Draw!")
        break

    is_x_turn = not is_x_turn