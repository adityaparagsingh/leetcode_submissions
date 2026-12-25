# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:

        def isSameTree(p,q):
            if not p and not q:
                return True
            
            if (p and not q) or (q and not p):
                return False
            if p.val != q.val:
                return False

            return isSameTree(p.left,q.left) and isSameTree(p.right,q.right)
        
        def has_subTree(root):
            if not root:
                return False
            
            if isSameTree(root,subRoot):
                return True
            
            return has_subTree(root.left) or has_subTree(root.right)
        
        return has_subTree(root)