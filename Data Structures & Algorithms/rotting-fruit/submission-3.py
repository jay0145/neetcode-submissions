class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = [(-1,0), (1,0), (0,-1), (0, 1)]

        queue = collections.deque()
        fresh = 0
        minutes = 0

        #count fresh fruit and add rotten fruit to queue
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    fresh += 1
                elif grid[row][col] == 2:
                    queue.append((row, col))
        
        while queue and fresh > 0:
            
            for i in range(len(queue)):
                row, col = queue.popleft()

                for dr, dc in DIRECTIONS:
                    newRow, newCol = row + dr, col + dc

                    if newRow in range(ROWS) and newCol in range(COLS) and grid[newRow][newCol] == 1:
                        fresh -= 1
                        grid[newRow][newCol] = 2
                        queue.append((newRow, newCol))


            minutes += 1

        
        return -1 if fresh else minutes
