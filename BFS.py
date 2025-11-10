from collections import deque

def breadth_first_search(graph, start, goal):
    # Queue to store nodes to visit
    queue = deque([start])
    # To keep track of visited nodes
    visited = set()

    while queue:
        node = queue.popleft()  # Remove the leftmost node (FIFO)
        if node not in visited:
            print(node, end=" ")  # Process the node
            visited.add(node)

            # If goal found, stop searching
            if node == goal:
                print("\nGoal node found:", goal)
                return True

            # Add all unvisited neighbors to the queue
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    queue.append(neighbor)

    print("\nGoal node not found.")
    return False


# Example usage
if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': []
    }

    print("Breadth First Search Traversal:")
    breadth_first_search(graph, 'A', 'F')
