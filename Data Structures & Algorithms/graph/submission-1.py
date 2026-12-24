from collections import deque

class Graph:
    
    def __init__(self):
      self.nodes: Dict[str, Set[int]] = dict()
      self._queue = deque()


    def _toKey(self, k: int) -> str:
      return str(k) if type(k) != str else k


    def addEdge(self, src: int, dst: int) -> None:
      srcNode = self._toKey(src)

      if not srcNode in self.nodes:
        self.nodes[srcNode] = set()

      self.nodes[srcNode].add(dst)


    def getVertexNeighbours(self, nodeId: int) -> int | None:
      nodeKey = self._toKey(nodeId)

      return self.nodes[nodeKey].copy() if nodeKey in self.nodes else None


    def removeEdge(self, src: int, dst: int) -> bool:
      srcNode = self._toKey(src)

      if not (srcNode in self.nodes and dst in self.nodes[srcNode]):
        return False

      self.nodes[srcNode].remove(dst)
      return True


    def hasPath(self, src: int, dst: int) -> bool:
      visited = set()

      startNodeNeighbours = self.getVertexNeighbours(src)
      endNodeNeighbours = self.getVertexNeighbours(dst)

      if not startNodeNeighbours and endNodeNeighbours:
        return False

      if src == dst:
        return True

      self._queue.append(src)
      visited.add(src)
      
      while self._queue:
        for _i in range(len(self._queue)):
          currentVertex = self._queue.popleft()

          if currentVertex == dst:
            return True

          currentVertexNeighbours = self.getVertexNeighbours(currentVertex)
          
          if not currentVertexNeighbours:
            continue

          for neighbour in currentVertexNeighbours:
            if neighbour not in visited:
                self._queue.append(neighbour)
                visited.add(neighbour)

      return False

        

      

