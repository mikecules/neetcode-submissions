class Solution:
    def scoreOfString(self, s: str) -> int:
        lenS = len(s)
        i = 0
        score = 0

        while (i + 1) < lenS:
          c1 = s[i]
          c2 = s[i + 1]
          score += abs(ord(c2) - ord(c1))
          i += 1

        return score