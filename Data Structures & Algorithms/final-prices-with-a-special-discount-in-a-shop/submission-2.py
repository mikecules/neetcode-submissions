class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
      finalDiscountedPrices = prices[:]
      indexStack = []

      for i, price in enumerate(finalDiscountedPrices):
        while indexStack and prices[indexStack[-1]] >= price:
          finalDiscountedPrices[indexStack.pop()] -= price

        indexStack.append(i)
        

      return finalDiscountedPrices
