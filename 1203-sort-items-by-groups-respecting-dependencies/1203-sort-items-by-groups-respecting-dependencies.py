from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
                
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id
        
        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1
                    
        def topo_sort(graph: defaultdict, indegree: List[int], nodes: List[int]) -> List[int]:
            queue = deque([node for node in nodes if indegree[node] == 0])
            order = []
            while queue:
                u = queue.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)
            return order if len(order) == len(nodes) else []
            
        item_order = topo_sort(item_graph, item_indegree, list(range(n)))
        if not item_order:
            return []
            
        group_order = topo_sort(group_graph, group_indegree, list(range(group_id)))
        if not group_order:
            return []
            
        ordered_groups = defaultdict(list)
        for item in item_order:
            ordered_groups[group[item]].append(item)
            
        ans = []
        for g in group_order:
            ans.extend(ordered_groups[g])
            
        return ans