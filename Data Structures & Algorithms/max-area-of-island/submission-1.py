class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res=0
        visited=set()
        rows=len(grid)
        cols=len(grid[0])
        directions=[[0,1],[0,-1],[1,0],[-1,0]]

        def bfs(r,c):
            size=0
            q=collections.deque()
            q.append((r,c))
            visited.add((r,c))
            while q:
                r,c=q.pop()
                size+=1
                for dr,dc in directions:
                    nr,nc=r+dr,c+dc
                    if nr in range(rows) and nc in range(cols) and (nr,nc) not in visited and grid[nr][nc]==1:
                        q.append((nr,nc))
                        visited.add((nr,nc))
            return size

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1 and (r,c) not in visited:
                    res=max(res,bfs(r,c))
        
        return res