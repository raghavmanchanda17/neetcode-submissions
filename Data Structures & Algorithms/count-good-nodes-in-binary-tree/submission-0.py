# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count=0
        def search(root,maximum):
            nonlocal count
            if not root:
                return None
            if root.val>=maximum:
                count+=1
                maximum=root.val
            search(root.left,maximum)
            search(root.right,maximum)
        search(root,-101)
        return count
            