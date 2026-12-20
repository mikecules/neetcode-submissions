class Solution:
    def confusingNumber(self, n: int) -> bool:
        confusingNumber = {
          '0': '0', 
          '1': '1',
          '6': '9',
          '8': '8',
          '9': '6'
          }
        nRList = list(str(n))
        nRList.reverse()
       
        
        nonZero = True

        rotatedStringChars = list()

        for l in nRList:
          if nonZero and l == '0':
            continue
          
          nonZero = False
            
          if not confusingNumber.get(l, False):
            return False
          
          rotatedStringChars.append(confusingNumber[l])

        print(rotatedStringChars)
        
        return bool( rotatedStringChars and int(''.join(rotatedStringChars)) != n)