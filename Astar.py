import heapq

def a_star_search(graph, start, goal, heuristic):
    # Priority queue for nodes to explore (min-heap)
    open_list = []
    heapq.heappush(open_list, (0, start))  # (f_score, node)

    # Dictionaries for tracking cost and path
    g_score = {start: 0}
    came_from = {}

    while open_list:
        # Get node with smallest f(n)
        current_f, current_node = heapq.heappop(open_list)

        # If goal is reached, reconstruct the path
        if current_node == goal:
            path = []
            while current_node in came_from:
                path.append(current_node)
                current_node = came_from[current_node]
            path.append(start)
            path.reverse()
            print("Path found:", " → ".join(path))
            print("Total cost:", g_score[goal])
            return path

        # Explore neighbors
        for neighbor, cost in graph.get(current_node, []):
            tentative_g = g_score[current_node] + cost

            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current_node
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic[neighbor]
                heapq.heappush(open_list, (f_score, neighbor))

    print("No path found.")
    return None


# Example usage
if __name__ == "__main__":
    # Graph: node -> [(neighbor, cost)]
    graph = {
        'A': [('B', 1), ('C', 3)],
        'B': [('D', 1), ('E', 4)],
        'C': [('F', 2)],
        'D': [],
        'E': [('F', 1)],
        'F': []
    }

    # Example heuristic values (straight-line estimates to goal)
    heuristic = {
        'A': 5,
        'B': 3,
        'C': 2,
        'D': 1,
        'E': 1,
        'F': 0
    }

    print("A* Search Path:")
    a_star_search(graph, 'A', 'F', heuristic)
