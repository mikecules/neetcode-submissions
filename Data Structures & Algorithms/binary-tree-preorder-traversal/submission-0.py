# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversalHelper(self, root: Optional[TreeNode], rootVals: List[int]) -> List[int]:
      if not root:
        return rootVals

      rootVals.append(root.val)

      if root.left:
        self.preorderTraversalHelper(root.left, rootVals)
      
      if root.right:
        self.preorderTraversalHelper(root.right, rootVals)

      
      return rootVals



      
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
      rootVals = []
      if not root:
        return rootVals
      
      return self.preorderTraversalHelper(root, rootVals)
        