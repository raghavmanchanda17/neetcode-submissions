class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF=2147483647
        directions=[[0,1],[0,-1],[1,0],[-1,0]]
        q=collections.deque()
        rows=len(grid)
        cols=len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==0:
                    q.append((r,c))
        level=1
        while q:
            for i in range(len(q)):
                r,c=q.popleft()
                for dr,dc in directions:
                    nr,nc=r+dr,c+dc
                    if nr in range(rows) and nc in range(cols) and grid[nr][nc]>level:
                        grid[nr][nc]=level
                        q.append((nr,nc))
            level+=1

