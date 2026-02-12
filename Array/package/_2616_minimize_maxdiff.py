"""Input: nums = [10,1,2,7,1,3], p = 2"""

from typing import List


def minimizeMax(nums: List[int], p: int) -> int:
    
    n = len(nums)
    nums.sort()
    print(nums)
    arr = []
    for i in range(1, n):
        arr.append(abs(nums[i-1] - nums[i]))
    print(arr)
print(minimizeMax([10,1,2,7,1,3],1))