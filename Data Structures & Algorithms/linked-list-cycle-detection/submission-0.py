# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def getEvenNode(node):
          return node.next.next if node and node.next and node.next.next else None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not (head and head.next):
          return False

        sequentialNode = head # node
        evenNode = getEvenNode(head) # node + 2

        while sequentialNode and evenNode:
          
          if sequentialNode == evenNode:
            return True

          sequentialNode = sequentialNode.next
          evenNode = getEvenNode(evenNode)
      
        return False


