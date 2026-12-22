from collections import deque

class MovingAverage:

    def __init__(self, size: int):
      self.size = size
      self.streamQ = deque()
      self.streamSum = 0.0


    def next(self, val: int) -> float:
      if len(self.streamQ) == self.size:
         self.streamSum -= self.streamQ.popleft()

      self.streamQ.append(val)
      self.streamSum += val

      return float(self.streamSum / len(self.streamQ))
     

    



        


# Your MovingAverage object will be instantiated and called as such:
# obj = MovingAverage(size)
# param_1 = obj.next(val)
