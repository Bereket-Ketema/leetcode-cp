from collections import defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        
        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        start = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start = node
                break
                
        path = []
        stack = [start]
        
        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
                
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]