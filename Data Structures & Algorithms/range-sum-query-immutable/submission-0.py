class NumArray:

    def __init__(self, nums: List[int]):
      self._prefixSum = None
      self.nums = nums.copy()
      self.generatePrefixSum()

    def generatePrefixSum(self) -> None:
      currentSum = 0
      self._prefixSum = [0] * len(self.nums)

      for i, n in enumerate(self.nums):
        currentSum += n
        self._prefixSum[i] = currentSum
        

    def sumRange(self, left: int, right: int) -> int:
      # nums = [1, 2, -3, 4, -10]
      # prefix_sum = [1, 3, 0, 4, -6]
      leftDiffSum = 0

      if left > 0:
        leftDiffSum = self._prefixSum[left - 1]

      return self._prefixSum[right] - leftDiffSum
      
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)