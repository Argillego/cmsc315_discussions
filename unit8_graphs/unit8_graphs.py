"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Handle a missing start node safely: if the node is not
    # in the graph, there is nothing to traverse.
    if start not in graph:
        return []

    # A queue (FIFO) is used because BFS must visit nodes in the
    # order they were discovered, level by level. The first node
    # discovered is the first one processed, which guarantees that
    # all nodes at distance k from the start are visited before
    # any node at distance k+1.
    queue = deque([start])

    # The visited set prevents revisiting nodes. Without it, any
    # graph containing a cycle would loop forever.
    visited = {start}

    # Records the order in which nodes are visited.
    order = []

    while queue:
        # Remove the node that has been waiting the longest (FIFO).
        current = queue.popleft()
        order.append(current)

        # Neighbors are added to the queue (not processed immediately)
        # so that they are processed only after every other node at
        # the current level has been processed. This is what makes the
        # traversal level by level. This is also how BFS differs from
        # depth-first search: DFS uses a stack (or recursion) and
        # follows one branch as deep as possible before backtracking,
        # while BFS explores all neighbors at the current level first.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # The graph models a small social network. Each node is a person,
    # and each edge is a friendship between two people. For example,
    # "Alice" is friends with "Bob" and "Carol".
    graph = {
        "Alice":   ["Bob", "Carol", "Dave"],
        "Bob":     ["Alice", "Erin"],
        "Carol":   ["Alice", "Dave", "Frank"],
        "Dave":    ["Alice", "Carol"],
        "Erin":    ["Bob", "Frank"],
        "Frank":   ["Carol", "Erin"],
        "Grace":   []  # Grace is not connected to anyone (disconnected node)
    }

    # Display the graph structure clearly, node by node.
    print("\n=== GRAPH STRUCTURE ===")
    for node, neighbors in graph.items():
        print(f"{node} -> {neighbors}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    # Select "Alice" as the starting node.
    start_node = "Alice"

    # BFS visits nodes level by level:
    # Level 0: Alice
    # Level 1: Bob, Carol, Dave (Alice's direct friends)
    # Level 2: Erin, Frank (friends of friends)
    # So the traversal order reflects distance from the start node.
    print("\n=== BFS TRAVERSAL ===")
    traversal = bfs(graph, start_node)
    print(f"BFS starting from '{start_node}': {traversal}")

    # Demonstrate the updated traversal after adding a new edge:
    # Grace (who was isolated) becomes friends with Erin.
    print("\n--- Adding edge: Grace <-> Erin ---")
    graph["Grace"].append("Erin")
    graph["Erin"].append("Grace")

    updated_traversal = bfs(graph, start_node)
    print(f"Updated BFS starting from '{start_node}': {updated_traversal}")
    print("Explanation: Grace is now reachable through Erin, who is at")
    print("level 2, so Grace is visited last, at level 3.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: Start from a different node ("Frank").
    # The traversal order changes because BFS explores levels
    # relative to the new starting node.
    print("\nEdge case 1 - Starting from a different node:")
    print(f"BFS starting from 'Frank': {bfs(graph, 'Frank')}")
    print("Explanation: the order is relative to the start node; Frank's")
    print("direct friends are visited first, then their friends.")

    # Edge case 2: Missing start node.
    # The bfs() function checks for this and returns an empty list
    # instead of crashing.
    print("\nEdge case 2 - Missing start node:")
    print(f"BFS starting from 'Zoe' (not in graph): {bfs(graph, 'Zoe')}")
    print("Explanation: the function safely returns [] because the node")
    print("does not exist in the graph.")

    # Edge case 3: Disconnected graph (a node with no edges).
    # BFS only visits nodes reachable from the start node; isolated
    # nodes are simply never visited.
    print("\nEdge case 3 - Disconnected graph:")
    print(f"BFS starting from 'Grace' (isolated originally): "
          f"{bfs({'Grace': [], 'Alice': ['Bob'], 'Bob': ['Alice']}, 'Grace')}")
    print("Explanation: only ['Grace'] is returned because there are no")
    print("edges from Grace; the other nodes are unreachable.")

    # Edge case 4: Empty graph.
    print("\nEdge case 4 - Empty graph:")
    print(f"BFS on an empty graph: {bfs({}, 'Alice')}")
    print("Explanation: an empty graph has no nodes, so the result is [].")


if __name__ == "__main__":
    main()