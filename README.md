🧠 AI 8-Puzzle Solver using BFS
📌 Project Overview

The 8-Puzzle Problem is a classic problem in Artificial Intelligence used to demonstrate search algorithms and problem-solving techniques.

The puzzle consists of eight numbered tiles and one blank space arranged in a 3×3 grid. The objective is to move the tiles into the correct position by sliding them into the blank space until the goal configuration is reached.

This project implements the Breadth First Search (BFS) algorithm to solve the puzzle and guarantee the shortest possible solution path.

🎯 Objective

The goal of this project is to demonstrate how Artificial Intelligence search algorithms can solve complex problems by exploring possible states and finding the optimal path to the goal state.

🧩 Problem Description

The puzzle consists of:

3 × 3 grid

8 numbered tiles (1-8)

1 blank tile represented by 0

Initial State Example
1 2 3
4 0 6
7 5 8
Goal State
1 2 3
4 5 6
7 8 0

The objective is to reach the goal configuration using the minimum number of moves.

⚙️ Algorithm Used
Breadth First Search (BFS)

Breadth First Search is an uninformed search algorithm that explores nodes level by level.

Working Principle

Start from the initial puzzle state

Insert the state into a queue

Remove a state from the queue

Check if it matches the goal state

Generate all possible neighboring states

Add unvisited states to the queue

Repeat until the goal state is found

BFS guarantees the shortest solution path.

🧠 State Space Representation

A problem in Artificial Intelligence is defined by:

Initial State

Goal State

Operators

State Space

Possible Moves

The blank tile can move:

Up

Down

Left

Right

Total possible states:

9! = 362,880
