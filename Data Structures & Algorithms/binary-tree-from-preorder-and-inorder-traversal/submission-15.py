# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        if not preorder:
            return None

        preIdx: int = 0
        idxs: dict[int, int] = {n:i for i,n in enumerate(inorder)}

        def dfs(l: int, r: int) -> Optional[TreeNode]:

            if l > r:
                return None

            nonlocal preIdx
            rootval = preorder[preIdx]
            preIdx += 1
            mid = idxs[rootval]

            root: TreeNode = TreeNode(rootval)
            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)
            return root

        return dfs(0, len(preorder) - 1)