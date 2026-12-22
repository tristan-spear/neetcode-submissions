class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        visited: set[tuple[int,int]] = set()

        def search(i: int, j: int, wordIdx) -> bool:

            if (i,j) in visited:
                return False

            else:
                 visited.add((i,j))

            if wordIdx == len(word):
                return True
            
            # check above
            if i > 0 and board[i-1][j] == word[wordIdx]:
                if search(i-1, j, wordIdx+1): return True

            # check below
            if i < len(board)-1 and board[i+1][j] == word[wordIdx]:
                if search(i+1, j, wordIdx+1): return True

            # check left
            if j > 0 and board[i][j-1] == word[wordIdx]:
                if search(i, j-1, wordIdx+1): return True

            # check right
            if j < len(board[i])-1 and board[i][j+1] == word[wordIdx]:
                if search(i, j+1, wordIdx+1): return True
            
            visited.remove((i,j))
            return False


        for i,row in enumerate(board):
            for j,letter in enumerate(row):
                if letter == word[0] and search(i, j, 1):
                    return True
        
        return False