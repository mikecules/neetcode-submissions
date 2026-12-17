import heapq
from math import floor

class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        copyOfGifts = gifts[:]
        heapq.heapify_max(copyOfGifts)

        for i in range(k):
            maxPile = heapq.heappop_max(copyOfGifts)
            possibleGiftsLeftBehind = floor(maxPile ** 0.5)

            if possibleGiftsLeftBehind != maxPile:
                maxGifts = maxPile - possibleGiftsLeftBehind
            else:
                maxGifts = maxPile

            if possibleGiftsLeftBehind:
                heapq.heappush_max(copyOfGifts, possibleGiftsLeftBehind)


        return sum(copyOfGifts)