class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj=[[] for _ in range(numCourses)]
        for i,j in prerequisites:
            adj[i].append(j)
        res=[]
        visited=set()
        cycle=set()
        def dfs(node):
            if node in cycle:
                return False
            if node in visited:
                return True
            if adj[node]==[]:
                res.append(node)
            visited.add(node)
            cycle.add(node)
            for pre in adj[node]:
                if not dfs(pre):
                    return False
            cycle.remove(node)
            res.append(node)
            return True
        for i in range(numCourses):
            if not dfs(i):
                return []
        return res 