class WordNode:

    def __init__(self):
        self.children: dict[str, WordNode] = {}
        self.isWordEnd: bool = False

class WordDictionary:

    def __init__(self):
        self.root: WordNode = WordNode()

    def addWord(self, word: str) -> None:
        currNode: WordNode = self.root
        for c in word:
            if not c in currNode.children:
                currNode.children[c] = WordNode()
            currNode = currNode.children[c]
        currNode.isWordEnd = True

    def search(self, word: str, startNode: WordNode = None) -> bool:
        
        currNode: WordNode
        
        if startNode:
            currNode = startNode
        else:
            currNode = self.root

        for i,c in enumerate(word):
            
            if c != '.' and c in currNode.children:
                currNode = currNode.children[c]
            
            elif c == '.' and currNode.children and i < len(word):
                return self.dfs(currNode, word[i+1:])

            elif not currNode.children or c != '.':
                return False

        return currNode.isWordEnd

    def dfs(self, curr: WordNode, substring: str) -> bool:
        
        for node in curr.children.values():   
            if self.search(substring, node):
                return True
        return False

