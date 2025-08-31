from collections import deque
graph={
    'A':['B','C'],
    'B':['D','E'],
    'C':['F'],
    'D':[],
    'E':['F'],
    'F':[]
}
def bfs(graph,start,goal=None):
    visited=set() #to avoid revisiting nodes
    queue=deque([start]) #initialize queue
    while queue:
        node=queue.popleft() #remove from front of queue
        if node not in visited:
            print(node,end="->") #visit the node
            visited.add(node)
            #if goal found, stop
            if goal is not None and node==goal:
                print("Goal found:",goal)
                return 
            #add unvisited neighbors to queue
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
        
print("BFS Traversal:")
bfs(graph,'A','F') 
    




