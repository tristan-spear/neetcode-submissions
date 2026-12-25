class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        solution: List[List[int]] = []
        visitedPac: dict[Tuple[int,int], bool] = {}
        visitedAtl: dict[Tuple[int,int], bool] = {}
        
        def checkPac(r: int, c: int) -> bool:
            
            if r == 0 or c == 0:
                return True    
            elif (r,c) in visitedPac:
                return visitedPac[(r,c)]

            val = heights[r][c]
            visitedPac[(r,c)] = False

            # up
            if r != 0 and val >= heights[r-1][c]:
                if checkPac(r-1, c):
                    visitedPac[(r,c)] = True
                    return True
            # down
            if r != len(heights) - 1 and val >= heights[r+1][c]:
                if checkPac(r+1, c):
                    visitedPac[(r,c)] = True
                    return True
            # left
            if c != 0 and val >= heights[r][c-1]:
                if checkPac(r, c-1):
                    visitedPac[(r,c)] = True
                    return True
            # right
            if c != len(heights[r]) - 1 and val >= heights[r][c+1]:
                if checkPac(r, c+1):
                    visitedPac[(r,c)] = True
                    return True

            return False
        
        
        
        def checkAtl(r: int, c: int) -> bool:
            
            if r+1 == len(heights) or c+1 == len(heights[r]):
                return True
                
            elif (r,c) in visitedAtl:
                return visitedAtl[(r,c)]

            val = heights[r][c]
            visitedAtl[(r,c)] = False

            # up
            if r != 0 and val >= heights[r-1][c]:
                if checkAtl(r-1, c):
                    visitedAtl[(r,c)] = True
                    return True
            # down
            if r != len(heights) - 1 and val >= heights[r+1][c]:
                if checkAtl(r+1, c):
                    visitedAtl[(r,c)] = True
                    return True
            # left
            if c != 0 and val >= heights[r][c-1]:
                if checkAtl(r, c-1):
                    visitedAtl[(r,c)] = True
                    return True
            # right
            if c != len(heights[r]) - 1 and val >= heights[r][c+1]:
                if checkAtl(r, c+1):
                    visitedAtl[(r,c)] = True
                    return True

            return False

        for x in range(len(heights)):
            for y in range(len(heights[x])):
                if checkPac(x,y) and checkAtl(x,y):
                    solution.append([x,y])

        return solution

        

        