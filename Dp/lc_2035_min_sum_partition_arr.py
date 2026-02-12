from typing import List
from collections import defaultdict
import bisect

def minimumDifference(nums: List[int]) -> int:
    target_len = len(nums)
    n = target_len//2
    total_sum = sum(nums)
    target_sum = total_sum//2
    left_arr = nums[:target_len]
    right_arr= nums[target_len:]
    left_subset = helper(left_arr)
    right_subset = helper(right_arr)
    min_diff = float('inf')
    for k in range(n + 1):
        left_sums = left_subset[k]
        right_sums = sorted(right_subset[n - k])
        for s_left in left_sums:
            target = target_sum - s_left
            idx = bisect.bisect_left(right_sums, target)
            for j in [idx, idx - 1]:
                if 0 <= j < len(right_sums):
                    s_total = s_left + right_sums[j]
                    diff = abs(total_sum - 2 * s_total)
                    min_diff = min(min_diff, diff)
    
    return min_diff    
    
def helper(nums):
    n = len(nums)
    subset_dict = defaultdict(list)
    def backtrack(index, current_k, current_sum):
        if index == n:
            subset_dict[current_k].append(current_sum)
            return
        backtrack(index+1, current_k, current_sum)
        backtrack(index+1, current_k+1, current_sum+nums[index])
    backtrack(0, 0, 0)
    return subset_dict

d = minimumDifference([2,-1,0,4,-2,-9])
print(d)