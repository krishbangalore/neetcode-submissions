# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None: 
            return None 

        target = val 

        if target> root.val: 
            return self.searchBST(root.right,target)
        elif target< root.val: 
            return self.searchBST(root.left,target)
        else: 
            return root 
            
        

