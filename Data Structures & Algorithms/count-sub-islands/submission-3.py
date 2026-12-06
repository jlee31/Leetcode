import sys
sys.setrecursionlimit(300000)
class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        rows = len(grid1)
        cols = len(grid1[0])
        ret = 0
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        visited = set()
        
        def dfs(r,c):
            if (r < 0 or r >= rows or
                c < 0 or c >= cols) or (r,c) in visited:
                return True
                
            

            if grid2[r][c] == 0:
                return True

            
            
            if (r,c) in visited:
                return True
            
            visited.add((r, c))

            up = dfs(r + 1, c)
            down = dfs(r - 1, c)
            left  = dfs(r, c - 1)
            right = dfs(r, c + 1)

            if grid1[r][c] != grid2[r][c]:
                return False

            if up and down and left and right and grid2[r][c] == 1:
                return True
            else:
                return False
      
        for r in range(rows):
            for c in range(cols):
                if grid2[r][c] == 1 and (r,c) not in visited:
                    if dfs(r, c):
                        ret += 1

        return ret


        