from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        if len(counts) <= k:
            return 0
        return sum(counts[:len(counts) - k])