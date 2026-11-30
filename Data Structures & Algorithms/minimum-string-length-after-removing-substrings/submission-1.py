class Solution:
    def minLength(self, s: str) -> int:
      stack = []

      for s1 in s:
      
        if stack and (stack[-1], s1) in [('A', 'B'), ('C', 'D')]:
          stack.pop()
        else:
          stack.append(s1)

      return len(stack)





