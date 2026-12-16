# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def postorderTraversalHelper(self, root: TreeNode, nodesVisited: List[int]) -> List[int]:
        if not root:
          return nodesVisited

        if root.left:
          self.postorderTraversalHelper(root.left, nodesVisited)
        
        if root.right:
          self.postorderTraversalHelper(root.right, nodesVisited)

        nodesVisited.append(root.val)

        return nodesVisited


        

    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
      return self.postorderTraversalHelper(root, [])
      