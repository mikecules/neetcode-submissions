class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()

        cookiePointer = 0
        totalKidsHappy = 0 
        totalCookies = len(s)
     
        if totalCookies == 0:
          return totalKidsHappy

        for greedFactor in g:
          cookieSize = s[cookiePointer]

          if greedFactor <= cookieSize:
            cookiePointer += 1
            totalKidsHappy += 1
          else:
            cookiePointer += 1
            
            while cookiePointer < totalCookies:
              if greedFactor <= s[cookiePointer]:
                totalKidsHappy += 1

                if cookiePointer == totalCookies - 1:
                  return totalKidsHappy
                break

              cookiePointer +=1

          if cookiePointer >= totalCookies:
            break
          

        return totalKidsHappy

