from typing import List
data = [1,2,3,3,2,2]

def longestSubarray(nums: List[int]) -> int:
    n = len(nums)
    max_or = 0
    for i in range(n):
        val = nums[i]
        max_or = max(max_or, val)
        for j in range(i+1, n):
            val&=nums[j]
            if val == 0: break
            max_or = max(max_or, val)
    max_len = 0
    count = 0
    for i in range(n):
        val = nums[i]
        if val == max_or:
            count+=1
        max_len = max(max_len, count)
        for j in range(i+1, n):
            val&=nums[j]
            if val == max_or:
                count+=1
            if val == 0: break
            max_len = max(max_len, count)
    return count
print(longestSubarray(data))