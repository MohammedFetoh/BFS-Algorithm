from collections import deque

#BFS algorithm
graph = {
    "mansora": ["talkha", "Elmahala"],
    "talka": ["mansora", "domyat", "Mit Ghamr"],
    "tanta": ["mansora", "Mit Ghamr"],
    "domyat": ["talkha"],
    "Mit Ghamr": ["talkha", "Elmahala"]
}

def bfs_shortest_path(graph, start, goal):
    queue = deque([[start]])   # paths
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None


path = bfs_shortest_path(graph, "tanta", "talkha")
print("Shortest path:", path)
