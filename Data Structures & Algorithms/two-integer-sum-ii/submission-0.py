class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
      left, right = 0, len(numbers) - 1

      while left < right:
        sumNumbers = numbers[left] + numbers[right]

        if sumNumbers == target:
          return [left + 1, right + 1]
        elif sumNumbers < target:
          left += 1
        else: 
          right -= 1

      
      return []
        

        