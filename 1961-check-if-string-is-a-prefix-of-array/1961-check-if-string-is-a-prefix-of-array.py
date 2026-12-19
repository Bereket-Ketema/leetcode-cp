from typing import List

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        curr = []
        curr_len = 0
        target_len = len(s)
        
        for word in words:
            curr.append(word)
            curr_len += len(word)
            
            if curr_len == target_len:
                return "".join(curr) == s
            if curr_len > target_len:
                return False
                
        return False