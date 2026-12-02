class Solution:
    def validPalindrome(self, s: str) -> bool:
      normalizedS = s.lower()
      
      def isPalindrome(left, right):
        if left == right:
          return True

        while left < right:
          if normalizedS[left] != normalizedS[right]:
            return False
          
          left += 1
          right -= 1

        return True

      l = 0
      r = len(s) - 1

      while l < r:
        if normalizedS[l] != normalizedS[r]:
          return isPalindrome(l + 1, r) or isPalindrome(l, r - 1)
        
        l += 1
        r -= 1

      return True