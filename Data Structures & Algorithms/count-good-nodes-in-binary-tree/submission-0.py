# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def count(node,biggest): 
            if node is None: 
                return 0 
            here = 0 
            if node.val >= biggest:
                here = 1 

            biggest = max(biggest,node.val)
            left = count(node.left,biggest)
            right= count(node.right,biggest) 
            return here + left + right 
        return count(root,root.val)
        