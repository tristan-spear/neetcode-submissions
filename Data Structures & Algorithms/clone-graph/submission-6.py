"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        visited: dict[int, 'Node'] = {}
        copyNode: 'Node' = Node(node.val) if node else None

        def dfs(orig: Optional['Node'], copy: Optional['Node']) -> None:

            if orig == None or orig.val in visited: 
                return

            visited[orig.val] = copy

            for orig_neighbor in orig.neighbors:
                
                copy_neighbor: 'Node'

                if orig_neighbor.val in visited:
                    copy_neighbor = visited[orig_neighbor.val]
                else:
                    copy_neighbor = Node(orig_neighbor.val)

                copy.neighbors.append(copy_neighbor)

                if orig != None or orig.val not in visited:
                    dfs(orig_neighbor, copy_neighbor)

        dfs(node, copyNode)
        return copyNode