class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
      currentSum = 0
      numsLen = len(nums)
      INVALID_MIN_LEN = numsLen * 2
      minLen = INVALID_MIN_LEN
      leftPtr = 0

      for rightPtr in range(len(nums)):
        currentSum += nums[rightPtr]

        while currentSum >= target:
          winLen = rightPtr - leftPtr + 1
          minLen = min(minLen, winLen)
          currentSum -= nums[leftPtr]
          leftPtr += 1

      return minLen if minLen != INVALID_MIN_LEN else 0
