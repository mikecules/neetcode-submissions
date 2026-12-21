class Solution:
    def countPathsHelper(self, grid: List[List[int]], visited: Set[Tuple[int,int]], totalRows: int, totalCols: int, row: int = 0, col: int = 0) -> int:
      currentLoc = (row, col)
      noPathExists = row == totalRows or col == totalCols or currentLoc in visited or grid[row][col] == 1

      if noPathExists:
        return 0
      elif row == (totalRows - 1) and col == (totalCols - 1):
        return 1

      totalPaths = 0
      visited.add(currentLoc)

      if (row + 1) < totalRows:
        totalPaths = self.countPathsHelper(grid, visited, totalRows, totalCols, row + 1, col)

      if (row - 1) >= 0:
        totalPaths += self.countPathsHelper(grid, visited, totalRows, totalCols, row - 1, col)

      if (col + 1) < totalCols:
        totalPaths += self.countPathsHelper(grid, visited, totalRows, totalCols, row, col + 1)

      if (col - 1) >= 0:
        totalPaths += self.countPathsHelper(grid, visited, totalRows, totalCols, row, col - 1)

      visited.remove(currentLoc)

      return totalPaths
      


    def countPaths(self, grid: List[List[int]]) -> int:
      return self.countPathsHelper(grid, set(), len(grid), len(grid[0]))

        