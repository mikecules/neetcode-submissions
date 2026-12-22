class Solution:
    def hammingWeight(self, n: int) -> int:
        i = n
        countBits = 0

        while i > 0:
          if i & 1:
            countBits += 1
            
          i = i >> 1

        return countBits

      
