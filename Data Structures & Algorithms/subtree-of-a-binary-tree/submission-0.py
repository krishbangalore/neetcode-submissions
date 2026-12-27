# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None:
             return False 
        def isSameTree(root,subroot):
            
            if root is None and subroot is None: 
                return True 
            if root is None  or subroot is None: 
                return  False 

            if root.val != subroot.val: 
                return False 

            left = isSameTree(root.left,subroot.left)
            right = isSameTree(root.right,subroot.right)
            return left and right 
      
        if isSameTree(root,subRoot): 
            return True 
      
        
        left = self.isSubtree(root.left,subRoot)
        right = self.isSubtree(root.right,subRoot)
        return left or right 
        
            


        