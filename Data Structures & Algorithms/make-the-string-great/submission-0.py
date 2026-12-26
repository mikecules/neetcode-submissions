class Solution:
    def makeGood(self, s: str) -> str:
      lettersStack = []

      for i in s:
        shouldRemoveStackPair = lettersStack and (lettersStack[-1].lower() == i.lower()) 
        shouldRemoveStackPair = shouldRemoveStackPair and (
          (lettersStack[-1].islower() and i.isupper()) or (lettersStack[-1].isupper() == i.islower()))

        if shouldRemoveStackPair:
          lettersStack.pop()
        else:
          lettersStack.append(i)

      return ''.join(lettersStack)        
