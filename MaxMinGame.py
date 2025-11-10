def minimax(depth, node_index, is_maximizing_player, values, max_depth):
    """
    A simple Minimax algorithm example using a binary game tree.

    depth: Current depth in the game tree
    node_index: Index of the current node in the values list
    is_maximizing_player: True if current move is for maximizer
    values: List of possible scores at leaf nodes
    max_depth: Maximum depth of the game tree
    """

    # Base case: if we reach the bottom of the tree, return the score
    if depth == max_depth:
        return values[node_index]

    # If it's the maximizer's turn
    if is_maximizing_player:
        best = float('-inf')

        # The maximizer chooses the maximum among two possible moves
        for i in range(2):
            val = minimax(depth + 1, node_index * 2 + i, False, values, max_depth)
            best = max(best, val)
        return best

    # If it's the minimizer's turn
    else:
        best = float('inf')

        # The minimizer chooses the minimum among two possible moves
        for i in range(2):
            val = minimax(depth + 1, node_index * 2 + i, True, values, max_depth)
            best = min(best, val)
        return best


# Example usage
if __name__ == "__main__":
    # Example game tree (values at leaf nodes)
    values = [3, 5, 2, 9]

    # Tree depth = log2(len(values)) = 2
    max_depth = 2

    print("The optimal value is:", minimax(0, 0, True, values, max_depth))
