"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        hset={}
        def dfs(node):
            if node in hset:
                return hset[node]
            copynode=Node()
            copynode.val=node.val
            hset[node]=copynode
            copynode.neighbors=[dfs(n) for n in node.neighbors]
            return copynode
        return dfs(node) if node else None

        