def dfs_infinite(graph, start, goal):
    print(start,end="=>")

    if start == goal:
        print("Goal found:", goal)
        return True
    
#explore neighbors
    for neighbor in graph[start]:
        if dfs_infinite(graph, neighbor, goal): #no visited set
            return True
    return False

#graph with a cycle
graph = {
    'A': ['B'],
    'B': ['C'],
    'C': ['A'] #cycle back to A
}
print("DFS Traverscal(infinite path problem):")
dfs_infinite(graph, 'A', 'C')
