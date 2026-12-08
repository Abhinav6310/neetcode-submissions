# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k
        def inorder(node):
            if node==None:
                return
            b = inorder(node.left)
            if b!=None:
                return b
            self.k = self.k-1
            if self.k==0:
                return node.val
            a = inorder(node.right)
            if a!=None:
                return a
            
        return inorder(root)