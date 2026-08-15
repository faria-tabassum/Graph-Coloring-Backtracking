# Graph Coloring Using Backtracking

## Description

This report implements the Graph Coloring Problem using Backtracking in Python. The program checks whether an undirected graph can be colored using a given number of colors without assigning the same color to adjacent vertices.

## What I Implemented in this report:
- Created a `GraphColor` class to organize the graph coloring operations.
- Initialized the number of vertices, colors, graph, and color assignments.
- Took `N`, `M`, and `K` as input.
- Created an adjacency matrix to represent the undirected graph.
- Stored each edge in both directions because the graph is undirected.
- Created a color assignment list for all vertices.
- Implemented a `solve()` function for recursive Backtracking.
- Tried all available colors for each vertex.
- Implemented an `isSafe()` function to check color conflicts with adjacent vertices.
- Used Backtracking to remove an invalid color assignment and try another color.
- Displayed the color assignment when a valid solution was found.
- Displayed a message when the graph could not be colored with the given number of colors.
- Tested the program with both possible and impossible coloring cases.

## Input
The program takes:N M K
followed by M edges.
Example:
4 5 3
0 1
0 2
1 2
1 3
2 3

## Output
For a valid coloring:
Coloring Possible with 3 Colors  
Color Assignment: [1, 2, 3, 1]

For an invalid coloring:
Coloring Not Possible with 2 Colors



