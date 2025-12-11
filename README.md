# Futoshiki Puzzle

Futoshiki (also known as *Unequal*) is a Japanese logic puzzle similar to Sudoku but with additional inequality constraints. The puzzle is played on an **N × N** grid using the numbers `1` to `N`.

## Overview

The objective of Futoshiki is to fill the grid so that:

- Each row contains all numbers from **1 to N** exactly once  
- Each column contains all numbers from **1 to N** exactly once  
- All **inequality constraints** (`<` and `>`) between adjacent cells are satisfied  
- Pre-filled numbers must remain unchanged  

## Rules

1. Fill the grid with numbers `1–N`.  
2. No number may repeat in any row.  
3. No number may repeat in any column.  
4. All inequality arrows must be respected:
   - `A < B` → A’s value must be smaller  
   - `A > B` → A’s value must be larger  
5. You cannot modify given (pre-filled) numbers.
