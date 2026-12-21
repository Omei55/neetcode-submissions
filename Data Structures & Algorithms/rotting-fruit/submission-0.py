class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        empty , fresh ,rotten = 0, 1 ,2
        r ,c = len(grid), len(grid[0])
        numFresh = 0
        q= deque()


        for rows in range(r):
            for cols in range(c):
                if grid[rows][cols] == rotten:
                    q.append((rows,cols))
                elif grid[rows][cols] == fresh:
                    numFresh += 1
        
        if numFresh == 0:
            return 0
        numMinutes = -1
        while q:
            numMinutes += 1
            for _ in range(len(q)):
                i , j = q.popleft()
                for x,z in [(i, j+1), (i+1,j), (i,j-1),(i-1,j)]:
                    if 0 <= x < r and 0<= z < c and grid[x][z] == fresh:
                        grid[x][z] = rotten
                        numFresh -= 1
                        q.append((x,z))
        if numFresh == 0:
            return numMinutes
        else:
            return -1

        