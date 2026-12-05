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
        
        hmap = defaultdict()

        def dfs(node):
            if node is None:
                return
            
            if node in hmap:
                return hmap[node]

            cloned = Node(node.val)
            hmap[node] = cloned

            for nxt in node.neighbors:
                cloned.neighbors.append(dfs(nxt))
            
            return cloned
        
        return dfs(node)