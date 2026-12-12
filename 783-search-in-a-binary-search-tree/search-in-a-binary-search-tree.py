# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        def search(root):
            if root is None:
                return
            if root.val == val:
                return root
            left =  search(root.left)
            if left:
                return left

            return search(root.right)
        return search(root)
       