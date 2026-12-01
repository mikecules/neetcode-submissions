class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        lenArr = len(arr)
        maxDigit = arr[lenArr - 1]
        i = lenArr - 2

        while i >= 0:
            currentDigit = arr[i]
            arr[i] = maxDigit

            if maxDigit < currentDigit:
                maxDigit = currentDigit

            i -= 1

        
        arr[-1] = -1
        return arr