class Solution:
    def arrangeCoins(self, n: int) -> int:
        numStairs = 0
        maxRows = n
        minRows = 0

        while minRows <= maxRows:
          guess = (minRows + maxRows) // 2
          possibleNumberOfStairs = (guess * (guess + 1)) / 2
          
          if possibleNumberOfStairs == n:
            return guess
          elif possibleNumberOfStairs > n:
            maxRows = guess - 1
          else:
            minRows = guess + 1

        return maxRows

          
