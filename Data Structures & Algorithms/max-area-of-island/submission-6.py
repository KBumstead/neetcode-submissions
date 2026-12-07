class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        maxArea = 0    
        
        def bfs(r, c):
            q = deque()
            q.append([r,c])
            visited.add((r,c))

            area = 0
            while q:
                r, c = q.popleft()
                area += 1
                directions = [
                    [1, 0],
                    [-1, 0],
                    [0, 1],
                    [0, -1]
                ]

                for dr, dc in directions:
                    row = r + dr
                    col = c + dc
                    if (
                        row < 0 or col < 0 or
                        row >= ROWS or col >= COLS or
                        (row, col) in visited or
                        grid[row][col] == 0
                    ):
                        continue
                    
                    q.append([row, col])
                    visited.add((row, col))
                    
            
            return area 


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r,c) not in visited:
                    maxArea = max(maxArea, bfs(r,c))

        return maxArea 