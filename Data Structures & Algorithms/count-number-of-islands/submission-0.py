class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        
        def dfs(r,c):
            visited.add((r,c))

            neighbors = [(-1,0), (1,0), (0,1), (0,-1)]

            for dr, dc in neighbors:
                dr,dc = r + dr, c + dc

                if 0<=dr<len(grid) and 0<=dc<len(grid[0]) and (dr,dc) not in visited and grid[dr][dc] == '1':
                    dfs(dr,dc)    


        islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' and (i,j) not in visited:
                    dfs(i,j)
                    islands += 1

        return islands                


        