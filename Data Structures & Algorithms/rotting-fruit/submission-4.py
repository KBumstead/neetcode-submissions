class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        fresh = set()

        q = deque()

        def addGrid(r, c):
            if(
                r < 0 or c <0 or 
                r >= ROWS or c >= COLS or
                (r,c) in visited or
                grid[r][c] == 0

            ):
                return
            fresh.remove((r,c))
            visited.add((r,c))
            q.append([r,c])
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh.add((r,c))
                if grid[r][c] == 2:
                    visited.add((r,c))
                    q.append([r,c])
                    
        
        minute = 0
        while q and fresh:
            for i in range(len(q)):
                r,c = q.popleft()
                directions = [[1,0], [-1, 0], [0, 1], [0, -1]]

                for dr, dc in directions:
                    addGrid(r + dr, c + dc)

            minute += 1

        if fresh:
            return -1
            
        return minute
                
