# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.

## Discussion Board Reflection

While completing this assignment, I learned how to represent a graph as an
adjacency list in Python and how to implement BFS using a deque as a queue.
The biggest takeaway was understanding *why* the FIFO queue matters: it
guarantees nodes are processed level by level, so the traversal order
reflects each node's distance from the starting node. I also learned to
track visited nodes with a set to prevent infinite loops on graphs with
cycles.

The main challenge I encountered was handling edge cases correctly. My
first version would crash if the start node was not in the graph, so I
added a check that safely returns an empty list for a missing start node.
Testing a disconnected graph also showed me that BFS only visits nodes
reachable from the start.

Conceptually, BFS explores level by level using a queue, while DFS follows
one branch as deep as possible using a stack or recursion. BFS fits
real-world problems like shortest-path routing in GPS navigation and
degrees-of-separation in social networks, while DFS suits tasks like
topological sorting and maze solving.