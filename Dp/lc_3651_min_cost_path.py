from typing import List
import bisect

class Solution:
    def minCost(self, grid: List[List[int]], k: int) -> int:
        flatten_grid = []
        m, n = len(grid), len(grid[0])
        for i in range(m):
            for j in range(n):
                flatten_grid.append((grid[i][j], i, j))
        flatten_grid.sort(key=lambda x:x[0])
        def get_teleport_area(self, i, j):
            bisect.bisect_left(flatten_grid, grid[i][j])
        def get_cost(self, i, j, k, cost):
            if i == m or j == n:
                return
            down = self.get_cost(grid, i+1, j, k)
            right = self.get_cost(grid, i, j+1, k)
            return min(down, right)

# sol = Solution()
# sol.minCost([[1,3,3],[2,5,4],[4,3,5]], 2)

def countMonobit(n: int) -> int:
    if n < 1:
        return 1
    count = 1
    for i in range(n+1):
        b = bin(i)[2:]
        print(b)
        if len(b) == b.count('1'):
            count+= 1
    return count

# print(countMonobit(4))
def finalElement(nums: List[int]) -> int:
    nums.sort()
    i, j = 0, len(nums)-1
    while True:
        if len(nums) > 1:
            nums.pop(0)
            i+=1
        if len(nums) > 1:
            nums.pop(-1)
            j-=1
        else:
            break
    return nums[0]

from collections import deque
q = deque()
q.pop

print(finalElement([1,5,2]))
print(finalElement([3,7]))