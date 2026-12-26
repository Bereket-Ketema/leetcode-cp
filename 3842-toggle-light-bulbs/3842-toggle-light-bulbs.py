class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        counts = Counter(bulbs)
        return sorted(b for b, c in counts.items() if c % 2 == 1)