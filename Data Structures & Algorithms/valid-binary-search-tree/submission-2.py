# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def check(root,lmin,rmax):
            if not root:
                return True
            if not (lmin<root.val<rmax):
                return False
            return check(root.left,lmin,root.val) and check(root.right,root.val,rmax)
        return check(root,-float('inf'),float('inf'))
        