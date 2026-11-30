class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj=[[] for _ in range(n)]
        for i in edges:
            adj[i[0]].append(i[1])
            adj[i[1]].append(i[0])
        visited=[0]*n
        count=0
        def dfs(i,adj,visited):
            stack=[i]
            visited[i]=1
            while stack:
                node=stack.pop()
                for neighbour in adj[node]:
                    if visited[neighbour]==0:
                        stack.append(neighbour)
                        visited[neighbour]=1
        for i in range(len(visited)):
            if visited[i]==0:
                count+=1
                dfs(i,adj,visited)
        return count

