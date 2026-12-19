# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        hm: dict[int, int] = {}
        for i,n in enumerate(inorder):
            hm[n] = i

        preIdx: int = 0

        def dfs(l: int, r: int) -> Optional[TreeNode]:
            if l > r: return None

            nonlocal preIdx

            rootval: int = preorder[preIdx]
            preIdx += 1
            root: TreeNode = TreeNode(rootval)
            m: int = hm[rootval]
            root.left = dfs(l, m - 1)
            root.right = dfs(m + 1, r)
            return root

        return dfs(0, len(preorder) - 1)