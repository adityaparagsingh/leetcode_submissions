# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        p = deque(preorder)
        n = len(preorder)
        lookup = {val:i for i,val in enumerate(inorder)}
        def rec(start,end):
            if start>end:
                return None
            else:
                cand = p.popleft()
                root = TreeNode(cand)
                middle = lookup[cand]
                root.left= rec(start,middle-1)
                root.right = rec(middle+1,end)
                return root
        return rec(0,n-1)