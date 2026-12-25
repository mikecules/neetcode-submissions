class MyQueue:

    def __init__(self):
      self.lifoStack = []
      self.fifoStack = []
        

    def push(self, x: int) -> None:
      self.lifoStack.append(x)

        

    def pop(self) -> int:
      if len(self.lifoStack):
        if not len(self.fifoStack):
          while len(self.lifoStack):
            self.fifoStack.append(self.lifoStack.pop())
      elif not len(self.fifoStack):
        return -1

      return self.fifoStack.pop()

     
        

    def peek(self) -> int:
      if len(self.fifoStack):
        return self.fifoStack[-1]
      elif len(self.lifoStack):
        return self.lifoStack[0]

      return -1
        

    def empty(self) -> bool:
      return len(self.fifoStack) == 0 and len(self.lifoStack) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()