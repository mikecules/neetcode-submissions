# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        current = head

        while current and current.val == val:
          current = current.next

        head = current
        prev = current

        while current:

          if current.val == val:
            # scan the list for consecutive values
            while current and current.val == val:
              ptr = current.next

              if current:
                current.next = None # delete the current node pointer
              
              current = ptr

            if not current: # we are at the end of the list so terminate previous
              prev.next = None
              break
          
            # otherwise join previous with the next current.val where current.val != val:
            prev.next = current

          prev = current
          current = current.next
        
        return head