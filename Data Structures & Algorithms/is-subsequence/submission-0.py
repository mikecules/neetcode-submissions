class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        sPtr = 0
        tPtr = 0
        lenS = len(s)
        lenT = len(t)

        while sPtr < lenS:
          sChar = s[sPtr]
          tMatchFound = False

          while tPtr < lenT:
            tChar = t[tPtr]

            if sChar == tChar:
              tPtr += 1
              tMatchFound = True
              break
            
            tPtr += 1

          if not tMatchFound:
            return False

          sPtr += 1

        return sPtr == lenS

