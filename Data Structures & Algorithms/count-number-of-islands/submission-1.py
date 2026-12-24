class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        visited: set[tuple[int,int]] = set()
        islands: int = 0
        
        def exploreIsland(x: int, y: int) -> None:
            
            if (x,y) in visited or x < 0 or x >= len(grid) or y < 0 or y >= len(grid[x]) or grid[x][y] == "0":
                return


            visited.add((x,y))

            # explore up
            exploreIsland(x-1, y)

            # explore down
            exploreIsland(x+1, y)

            # explore left
            exploreIsland(x, y-1)

            # explore right
            exploreIsland(x, y+1)
        
        for x,row in enumerate(grid):
            for y,val in enumerate(grid[x]):
                if val == "1" and (x,y) not in visited:
                    islands += 1
                    exploreIsland(x,y)

        return islands