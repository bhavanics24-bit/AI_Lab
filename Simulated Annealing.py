import random
import math

def conflicts(board):
    count = 0
    for i in range(8):
        for j in range(i + 1, 8):
            if abs(board[i] - board[j]) == abs(i - j):
                count += 1
    return count

def simulated_annealing():
    board = [random.randint(0, 7) for _ in range(8)]
    T = 100

    while T > 0.1:
        if conflicts(board) == 0:
            return board

        new_board = board.copy()
        col = random.randint(0, 7)
        new_board[col] = random.randint(0, 7)

        delta = conflicts(board) - conflicts(new_board)

        if delta > 0 or random.random() < math.exp(delta / T):
            board = new_board

        T *= 0.99

    return board

result = simulated_annealing()
print("Board:", result)
print("Conflicts:", conflicts(result))
