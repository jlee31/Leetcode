"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import defaultdict 

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        d = {}

        def dfs(node):
            if not node:
                return
            if node in d:
                return d[node]
            
            n = Node(node.val)
            d[node] = n
            
            for nxt in node.neighbors:
                n.neighbors.append(dfs(nxt))

            return n
            
        return dfs(node)