#DFS implementation in Python
graph={
    'A':['B'],
    'B':['C'],
    'C':['A'] #cycle back to A
}
visited=set()
def dfs(visited, graph, node):
    if node not in visited:
        print(node, end="=>")
        visited.add(node)
        for neighbor in graph[node]:
            dfs(visited, graph, neighbor)
dfs(visited,graph,'A')