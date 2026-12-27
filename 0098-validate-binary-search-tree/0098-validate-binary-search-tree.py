# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        stack = []

        def inorder(node):
            if not node:
                return

            inorder(node.left)
            stack.append(node.val)
            inorder(node.right)

        inorder(root)
        
        for i in range(1, len(stack)):
            if stack[i] <= stack[i-1]:
                return False

        return True
