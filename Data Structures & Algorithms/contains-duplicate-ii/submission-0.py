class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
      numsIndexMap = dict()

      for idx in range(len(nums)):
        key = str(nums[idx])

        if key in numsIndexMap and (idx - numsIndexMap[key]) <= k:
          return True

        numsIndexMap[key] = idx

      return False