class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific=set()
        atlantic =set()
        rows=len(heights)
        cols=len(heights[0])
        directions=[[0,1],[0,-1],[1,0],[-1,0]]
        def pacificdfs(r,c):
            pacific.add((r,c))
            for dr,dc in directions:
                nr,nc=r+dr,c+dc
                if nr in range(rows) and nc in range(cols) and heights[nr][nc]>=heights[r][c] and (nr,nc) not in pacific:
                    pacificdfs(nr,nc)
        def atlanticdfs(r,c):
            atlantic.add((r,c))
            for dr,dc in directions:
                nr,nc=r+dr,c+dc
                if nr in range(rows) and nc in range(cols) and heights[nr][nc]>=heights[r][c] and (nr,nc) not in atlantic:
                    atlanticdfs(nr,nc)
        for r in range(rows):
            pacificdfs(r,0)
            atlanticdfs(r,cols-1)
        for c in range(cols):
            pacificdfs(0,c)
            atlanticdfs(rows-1,c)
        res=[]
        for p in pacific:
            if p in atlantic:
                res.append(p)
        return res