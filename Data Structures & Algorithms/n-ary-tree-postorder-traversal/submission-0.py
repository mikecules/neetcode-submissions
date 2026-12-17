"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorderHelper(self, root, visitedNodes: List[int]) -> List[int]:
      if not root:
        return visitedNodes

      children = root.children

      for child in children:
        self.postorderHelper(child, visitedNodes)

      visitedNodes.append(root.val)

      return visitedNodes

    def postorder(self, root: 'Node') -> List[int]:
        visitedNodes = []

        if not root:
          return visitedNodes

        return self.postorderHelper(root, visitedNodes)