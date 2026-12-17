# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def inOrderTraverse(self, r: TreeNode, visitedNodes: List[int], branchCountDict: dict[str, int]) -> Tuple[List[int], bool]:
      if not r:
        return visitedNodes, branchCountDict

      if r.left:
        branchCountDict['left'] = branchCountDict.get('left', 0) + 1
        self.inOrderTraverse(r.left, visitedNodes, branchCountDict)
      
      visitedNodes.append(r.val)
      
      if r.right:
        branchCountDict['right'] = branchCountDict.get('right', 0) + 1
        self.inOrderTraverse(r.right, visitedNodes, branchCountDict)

      return visitedNodes, branchCountDict



    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
      a, sizeA = self.inOrderTraverse(p, [], dict())
      b, sizeB = self.inOrderTraverse(q, [], dict())
     
        
      return a == b and sizeA == sizeB
        