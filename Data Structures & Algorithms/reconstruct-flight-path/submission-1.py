from collections import defaultdict
from typing import List


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(list)
        # Sort tickets in reverse lexical order so we can pop() the smallest destination in O(1)
        for src, dst in sorted(tickets, reverse=True):
            adj[src].append(dst)
        
        res = []
        
        def dfs(airport: str) -> None:
            while adj[airport]:
                next_dest = adj[airport].pop()
                dfs(next_dest)
            res.append(airport)
            
        dfs("JFK")
        return res[::-1]
