class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
      dupSet = set()
      uniqueSet = set()

      for n in nums:
        notInDupSet = n not in dupSet

        if n in uniqueSet and notInDupSet:
          dupSet.add(n)
          uniqueSet.remove(n)
        elif notInDupSet:
          uniqueSet.add(n)

      return max(uniqueSet) if len(uniqueSet) else -1
        