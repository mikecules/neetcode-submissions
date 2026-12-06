class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        lowGuess = 1
        highGuess = num

        while lowGuess <= highGuess:
          midGuess = (lowGuess + highGuess) // 2
          guessSquare =  midGuess ** 2

          if guessSquare == num:
            return True
          elif guessSquare > num:
            highGuess = midGuess - 1
          else:
            lowGuess = midGuess + 1

        return False
