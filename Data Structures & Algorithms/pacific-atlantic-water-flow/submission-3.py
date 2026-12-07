class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        ret = []
        visited_pac = set()
        visited_atl = set()

        def dfs(r,c,visited):
            if (r < 0 or r >= rows or
                c < 0 or c >= cols):
                return

            curr = heights[r][c]
            
            if (r,c) in visited:
                return

            visited.add((r,c))

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (nr,nc) in visited:
                    continue
                
                if (nr < 0 or nr >= rows or nc < 0 or nc >= cols):
                    continue

                

                if heights[nr][nc] >= heights[r][c]:
                    
                    dfs(nr, nc, visited)
            
            

        for r in range(rows):
            for c in range(cols):
# Pacific: Is the cell in the first row OR first column?
                if r == 0 or c == 0:
                    dfs(r,c,visited_pac)


# Atlantic: Is the cell in the last row OR last column?
                if r == rows - 1 or c == cols - 1:
                    dfs(r,c,visited_atl)

        for place in visited_atl:
            if place in visited_pac:
                ret.append([place[0], place[1]])
        return ret