class Solution:
    def appealSum(self, s: str) -> int:
        last_pos = {}
        total = 0
        curr = 0

        for i, ch in enumerate(s):
            curr += i - last_pos.get(ch, -1)
            total += curr
            last_pos[ch] = i

        return total