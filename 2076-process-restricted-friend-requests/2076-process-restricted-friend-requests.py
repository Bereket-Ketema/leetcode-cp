class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                parent[ra] = rb
            elif rank[ra] > rank[rb]:
                parent[rb] = ra
            else:
                parent[rb] = ra
                rank[ra] += 1

        ans: list[bool] = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                ans.append(True)
                continue

            allowed = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    allowed = False
                    break

            ans.append(allowed)
            if allowed:
                union(ru, rv)

        return ans