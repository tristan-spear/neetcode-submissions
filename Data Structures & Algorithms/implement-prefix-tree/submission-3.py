class PrefixNode:
    
    def __init__(self):
        self.children: dict[str, PrefixNode] = {}
        self.isEnd: bool = False


class PrefixTree:

    def __init__(self):
        self.root: PrefixNode = PrefixNode()

    def insert(self, word: str) -> None:
        currNode: PrefixNode = self.root
        for c in word:
            if not currNode.children.get(c): 
                currNode.children[c] = PrefixNode()
            
            currNode = currNode.children[c]

        currNode.isEnd = True


    def search(self, word: str) -> bool:
        currNode: PrefixNode = self.root
        for c in word:
            if not currNode.children.get(c): 
                return False
            
            currNode = currNode.children[c]
        
        return currNode.isEnd

    def startsWith(self, prefix: str) -> bool:
        currNode: PrefixNode = self.root
        for c in prefix:
            if not currNode.children.get(c): 
                return False
            
            currNode = currNode.children[c]
        
        return True
        
        