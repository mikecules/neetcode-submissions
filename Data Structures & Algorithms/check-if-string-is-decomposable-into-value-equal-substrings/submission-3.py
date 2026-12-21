class Solution:
    def isDecomposable(self, s: str) -> bool:
      n = len(s)
      left = 0
      right = left

      pairFound = False

      while right < n:
        while right < n and s[left] == s[right]:
          right += 1

        length = right - left
        lenMod3 = length % 3

        # we have more than sequences of 3
        if lenMod3 == 1:
          return False
        # we have a sequence of 2 so two cases...
        elif lenMod3 == 2:
          # if this is not our first pair - mark it
          if not pairFound: 
            pairFound = True
          else: # this is our 1+ pair so we have a violation...
            return False

        left = right

      return pairFound


     