class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        visited = set()
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        def dfs(r,c):
            if (r < 0 or c < 0 or r >= rows or c >= cols):
                return
            if (r,c) in visited:
                return
            visited.add((r,c))
            board[r][c] = "A"
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (nr,nc) in visited:
                    continue
                
                if (nr < 0 or nr >= rows or nc < 0 or nc >= cols):
                    continue

                if board[nr][nc] == "O":
                    dfs(nr,nc)
        
        for r in range(rows):
            for c in range(cols):
                if r == 0 or c == 0 or r == rows - 1 or c == cols - 1:
                    if board[r][c] == "O":
                        board[r][c] == "A"
                        dfs(r,c)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] != "A":
                    board[r][c] = "X"
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "A":
                    board[r][c] = "O"

        return        