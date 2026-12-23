from collections import deque

class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
      visited = set()
      queue = deque()
      totalRows = len(grid)
      totalCols = len(grid[0])
      lenPath = 0

      if grid[0][0] == 1:
        return -1

      queue.append((0,0))
      visited.add((0,0))

      searchIncrements = [[1, 0], [0, 1], [-1, 0], [0, -1]]

      while queue:
        for _i in range(len(queue)):
          currentRow, currentCol = queue.popleft()

          if currentRow == (totalRows - 1) and currentCol == (totalCols - 1):
              return lenPath if grid[currentRow][currentCol] == 0 else -1
        
          for rowInc, colInc in searchIncrements:
            nextRow = currentRow + rowInc
            nextCol = currentCol + colInc
            isInvalidPath = nextRow == totalRows or nextCol == totalCols or min(nextRow, nextCol) < 0 or grid[nextRow][nextCol] == 1 or (nextRow, nextCol) in visited

            if isInvalidPath:
              continue

            visited.add((nextRow, nextCol))
            queue.append((nextRow, nextCol))

        lenPath += 1

      return -1


