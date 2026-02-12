from typing import List
from collections import Counter

datas = [
    [["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]],
    [["8","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]
]

def isValidSudoku(board: List[List[str]]) -> bool:
    n = len(board)
    for i in range(n):
        list_row = [board[row][0] for row in range(n) if board[row][0].isdigit()]
        counter_row = Counter(list_row)
        list_col = [val for val in board[i] if val.isdigit()]
        counter_col = Counter(list_col)
        if not (list_col or list_row): return False
        if max(counter_row.values()) > 1 or max(counter_col.values()) > 1:
            return False
    return True

def helper(matrix, m, n):
    validator = []
    for i in range(m):
        for j in range(n):
            validator.append(matrix[i][j])
    if validator:
        counter = Counter(validator)
        maxi = max(counter.values)
        return maxi == 1
    return False
print(isValidSudoku(datas[1]))