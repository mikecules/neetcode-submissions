class Solution:
    def arrangeCoins(self, n: int) -> int:
        numStairs = 0
        stairsLeft = n
        stairLevel = 0

        while stairsLeft > 0:
          stairsLeft -= (stairLevel + 1)

          if stairsLeft < 0:
            break
            
          stairLevel += 1

        return stairLevel

          
