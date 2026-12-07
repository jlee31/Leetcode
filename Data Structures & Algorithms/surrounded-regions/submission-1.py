class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        directions = [(0,1), (1,0), (-1,0), (0,-1)]

        def dfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return

            if board[r][c] != "O":
                return

            board[r][c] = "A"

            for dr, dc in directions:
                dfs(r + dr, c + dc)

        # Mark border-connected regions
        for r in range(rows):
            for c in range(cols):
                if r == 0 or c == 0 or r == rows - 1 or c == cols - 1:
                    dfs(r, c)

        # Capture surrounded regions and restore safe regions
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "A":
                    board[r][c] = "O"
                elif board[r][c] == "O":
                    board[r][c] = "X"