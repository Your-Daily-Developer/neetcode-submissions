class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        parent = list(range(n))
        
        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        for a, b in edges:
            pa, pb = find(a), find(b)
            if pa == pb:          # cycle detected
                return False
            parent[pa] = pb
        
        return True