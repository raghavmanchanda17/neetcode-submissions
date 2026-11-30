# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def depth(node):
            if not node:
                return 0
            return 1+max(depth(node.left),depth(node.right))
        def helper(node):
            nonlocal res
            if not node:
                return
            res=max(res,depth(node.left)+depth(node.right))
            helper(node.left)
            helper(node.right)
        res=0
        helper(root)
        return res

        