class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
      lenArr = len(arr)
      sumArr = sum(arr[:k])
      left = 0
      right = k - 1
      numSubArr = 0

      while right < lenArr:
        average = sumArr / k

        if average >= threshold:
          numSubArr += 1 

        right += 1

        if right == lenArr:
          break

        winSize = right - left + 1

        if winSize > k:
          sumArr -= arr[left]
          left += 1
        
        sumArr += arr[right]

      return numSubArr
