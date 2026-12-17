from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
                
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
                
        ans = max(left)
        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
                
        for i in range(1, n - 1):
            diff_sum = nums[i + 1] - nums[i - 1]
            if diff_sum % 2 == 0:
                d = diff_sum // 2
                
                can_left = (i >= 2 and nums[i - 1] - nums[i - 2] == d)
                left_len = left[i - 1] if can_left else 1
                
                can_right = (i <= n - 3 and nums[i + 2] - nums[i + 1] == d)
                right_len = right[i + 1] if can_right else 1
                
                ans = max(ans, left_len + 1 + right_len)
                
        return ans