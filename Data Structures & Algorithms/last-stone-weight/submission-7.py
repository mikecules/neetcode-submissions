from _heapq import heapify
import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
      if len(stones) == 1:
        return 1

      stoneHeaped = stones.copy()
      heapq.heapify_max(stoneHeaped)


      while len(stoneHeaped) > 1:
        firstHeavyStone = heapq.heappop_max(stoneHeaped)
        secondHeavyStone = heapq.heappop_max(stoneHeaped)

        if firstHeavyStone == secondHeavyStone:
          continue
        elif secondHeavyStone < firstHeavyStone:
          heapq.heappush_max(stoneHeaped, firstHeavyStone - secondHeavyStone)

      return 0 if not len(stoneHeaped) else stoneHeaped[0]



