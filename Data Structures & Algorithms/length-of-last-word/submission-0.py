class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        lenS = len(s)

        i = lenS - 1
        lenLastWord = 0

        while i >= 0:
          c = s[i]

          if c == ' ' and lenLastWord > 0:
            break

          while c == ' ' and i >= 0:
            i -= 1
            c = s[i]
          
          if c != ' ':
            lenLastWord += 1

          i -= 1

        return lenLastWord