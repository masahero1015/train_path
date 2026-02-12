import sys

def solve():
    graph = {}
    nodes = set()
    
    lines = sys.stdin.readlines()
    if not lines:
        return

    for line in lines:
        if not line.strip():
            continue
        
        parts = line.split(',')
        u = int(parts[0].strip())
        v = int(parts[1].strip())
        dist = float(parts[2].strip())
        
        if u not in graph: graph[u] = []
        if v not in graph: graph[v] = []
        graph[u].append((v, dist))
        graph[v].append((u, dist))
        nodes.update([u, v])

    max_dist = -1.0
    best_path = []

    def find_longest_path(current_node, current_path, current_dist, visited):
        nonlocal max_dist, best_path

        if current_dist > max_dist:
            max_dist = current_dist
            best_path = list(current_path)

        if current_node in graph:
            for neighbor, weight in graph[current_node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    current_path.append(neighbor)
                    find_longest_path(neighbor, current_path, current_dist + weight, visited)
                    
                    current_path.pop()
                    visited.remove(neighbor)

    for start_node in nodes:
        find_longest_path(start_node, [start_node], 0.0, {start_node})

    for node_id in best_path:
        print(node_id)
       
if __name__ == "__main__":
    solve()