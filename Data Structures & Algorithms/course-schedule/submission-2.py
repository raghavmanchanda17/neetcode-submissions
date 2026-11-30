class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj=[[] for _ in range(numCourses)]
        for i,j in prerequisites:
            adj[i].append(j)
        visited=set()
        def dfs(node):
            if node in visited:
                return False
            if adj[node]==[]:
                return True
            visited.add(node)
            for child in adj[node]:
                if not dfs(child):
                    return False
            visited.remove(node)
            adj[node]=[]
            return True
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True