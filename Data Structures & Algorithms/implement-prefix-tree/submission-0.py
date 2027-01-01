class TrieNode:
  def __init__(self):
    self.children = dict()
    self.isWord = False

  def hasChildren(self) -> bool:
    return len(self.children) > 0

  def hasChild(self, k: str) -> bool:
    return k.lower() in self.children

  def getChild(self, k: str) -> Self | None:
    key = k.lower()
    
    if not self.hasChild(key):
      return None

    return self.children[key]

  def addChild(self, k: str) -> Self:
    key = k.lower()

    if not self.hasChild(key):
      self.children[key] = TrieNode()

    return self.children[key] 


class PrefixTree:
    def __init__(self):
      self.head = TrieNode()
        

    def insert(self, word: str) -> None:
      current = self.head

      for w in word:
        current = current.addChild(w)

      current.isWord = True


    def search(self, word: str) -> bool:
      current = self.head

      for w in word:
        child = current.getChild(w)
        if not child:
          return False
        
        current = child

      
      return current.isWord

        

    def startsWith(self, prefix: str) -> bool:
      current = self.head

      for w in prefix:
        child = current.getChild(w)

        if not child:
          return False

        current = child

      return True

        
        