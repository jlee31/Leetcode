from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        numOranges = 0
        length = 0
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        # since its a multi BFS question
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i,j))
                if grid[i][j] == 1:
                    numOranges += 1
        
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if ((0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1)):
                        # grid[nr][nc] = grid[r][c] + 1
                        grid[nr][nc] = 2
                        numOranges -= 1
                        q.append((nr, nc))
                        
            length += 1

        
        if numOranges > 0:
            return -1
        else:
            return max(length - 1, 0)

