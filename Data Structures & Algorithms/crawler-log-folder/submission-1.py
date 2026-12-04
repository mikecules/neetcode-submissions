class Solution:
    def minOperations(self, logs: List[str]) -> int:
        folderStack = []

        for l in logs:
          if l == './':
            continue

          if l == '../' and folderStack:
            folderStack.pop()
          elif l != '../' and l[-1] == '/':
            folderStack.append(l)
          
        return len(folderStack)