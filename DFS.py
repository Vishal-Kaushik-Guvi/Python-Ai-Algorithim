def depth_first_search(graph, start, goal):
    # Stack to store the nodes to visit
    stack = [start]
    # To keep track of visited nodes
    visited = set()

    while stack:
        node = stack.pop()  # Take the top node
        if node not in visited:
            print(node, end=" ")  # Process the node (for demonstration)
            visited.add(node)

            # If goal found, stop searching
            if node == goal:
                print("\nGoal node found:", goal)
                return True

            # Add neighbors to stack (reverse to maintain left-to-right order)
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)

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

    print("Depth First Search Traversal:")
    depth_first_search(graph, 'A', 'F')
