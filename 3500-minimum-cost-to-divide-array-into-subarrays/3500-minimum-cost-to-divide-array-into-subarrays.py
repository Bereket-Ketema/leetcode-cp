from itertools import accumulate
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        prefix_nums = [0] + list(accumulate(nums))
        prefix_cost = [0] + list(accumulate(cost))
 
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            for j in range(i):
                subarray_cost = prefix_nums[i] * (prefix_cost[i] - prefix_cost[j])
                penalty_cost = k * (prefix_cost[n] - prefix_cost[j])
                
                dp[i] = min(dp[i], dp[j] + subarray_cost + penalty_cost)
                
        return dp[n]