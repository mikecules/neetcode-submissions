class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        lenNums = len(nums)

        if lenNums <= 1:
          return 

        left = 0
        right = left + 1

        while right < lenNums:
          while left < lenNums and nums[left] > 0:
            left += 1

          if left >= lenNums:
            return
          
          right = left + 1

          while right < lenNums and nums[right] == 0:
            right += 1

          if right >= lenNums:
            return

          nums[left], nums[right] = nums[right], nums[left]
          left += 1



        