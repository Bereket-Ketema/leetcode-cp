from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        
        def sum_subarray_mins() -> int:
            total = 0
            stack = []
            for i in range(n + 1):
                curr = nums[i] if i < n else float('-inf')
                while stack and nums[stack[-1]] > curr:
                    mid = stack.pop()
                    left = mid - (stack[-1] if stack else -1)
                    right = i - mid
                    total += nums[mid] * left * right
                stack.append(i)
            return total

        def sum_subarray_maxs() -> int:
            total = 0
            stack = []
            for i in range(n + 1):
                curr = nums[i] if i < n else float('inf')
                while stack and nums[stack[-1]] < curr:
                    mid = stack.pop()
                    left = mid - (stack[-1] if stack else -1)
                    right = i - mid
                    total += nums[mid] * left * right
                stack.append(i)
            return total

        return sum_subarray_maxs() - sum_subarray_mins()