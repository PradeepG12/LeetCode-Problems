from typing import List
#dp
def lenOfVDiagonal(grid: List[List[int]]) -> int:
    maxi = 0
    m, n = len(grid), len(grid[0])
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                if i == n-1 and j == n-1:
                    diagnol_len = helper(grid, i-1, j-1, 1)
                
                diagnol_len = helper(grid, i+1, j+1,)
                maxi = max()

def helper(grid, i, j, length, has_turn=False):
    m = len(grid)
    n = len(grid[0])
    if j == n-1 and i == m-1:
        return
    elif i == n-1 and j == 0:
        return
    elif j == n-1 and not has_turn:
        j -= 1
        i += 1
        has_turn = True
    elif j == 0 and not has_turn:
        j += 1
        i -= 1
    elif i == m-1 and not has_turn:
        i -= 1
        j -= 1
        has_turn = True
    else:
        i += 1
        j += 1
    return helper(grid, i, j, has_turn)
    