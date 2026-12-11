class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False
            
        prefix = [n] * (m + 1)
        prefix[0] = -1
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            prefix[i + 1] = j
            j += 1
            
        if prefix[m] < n:
            return True
            
        suffix = [-1] * (m + 1)
        suffix[m] = n
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suffix[i] = j
            j -= 1
            
        for i in range(m):
            if prefix[i] < n and suffix[i + 1] > -1:
                if prefix[i] + 1 < suffix[i + 1]:
                    return True
                    
        return False