"""Generate and display Sudoku puzzles.

This module can be used as a script to generate a new Sudoku puzzle
along with its solution.  The generation algorithm creates a fully
solved grid using backtracking and then removes numbers while
maintaining a unique solution.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import List, Optional, Tuple

Grid = List[List[int]]


def create_empty_grid() -> Grid:
    """Return a 9x9 grid filled with zeros."""

    return [[0 for _ in range(9)] for _ in range(9)]


def find_empty_cell(grid: Grid) -> Optional[Tuple[int, int]]:
    """Find the next empty cell (marked with 0)."""

    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                return row, col
    return None


def is_valid(grid: Grid, row: int, col: int, num: int) -> bool:
    """Check whether placing ``num`` in ``grid[row][col]`` is valid."""

    if any(grid[row][c] == num for c in range(9)):
        return False
    if any(grid[r][col] == num for r in range(9)):
        return False

    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if grid[r][c] == num:
                return False
    return True


def solve_grid(grid: Grid) -> bool:
    """Solve the Sudoku grid using backtracking."""

    empty = find_empty_cell(grid)
    if not empty:
        return True
    row, col = empty

    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num
            if solve_grid(grid):
                return True
            grid[row][col] = 0
    return False


def count_solutions(grid: Grid) -> int:
    """Count the number of possible solutions for a grid."""

    empty = find_empty_cell(grid)
    if not empty:
        return 1
    row, col = empty
    solutions = 0

    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num
            solutions += count_solutions(grid)
            if solutions > 1:
                break
            grid[row][col] = 0

    grid[row][col] = 0
    return solutions


def generate_solved_grid() -> Grid:
    """Generate a fully solved Sudoku grid."""

    grid = create_empty_grid()
    numbers = list(range(1, 10))

    def fill_cell(row: int, col: int) -> bool:
        if row == 9:
            return True
        next_row, next_col = (row, col + 1) if col < 8 else (row + 1, 0)

        random.shuffle(numbers)
        for num in numbers:
            if is_valid(grid, row, col, num):
                grid[row][col] = num
                if fill_cell(next_row, next_col):
                    return True
                grid[row][col] = 0
        return False

    fill_cell(0, 0)
    return grid


def remove_numbers(grid: Grid, attempts: int = 5) -> Grid:
    """Remove numbers from the grid while keeping a unique solution."""

    puzzle = [row[:] for row in grid]
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)

    while cells and attempts > 0:
        row, col = cells.pop()
        backup = puzzle[row][col]
        puzzle[row][col] = 0

        copy = [row[:] for row in puzzle]
        solutions = count_solutions(copy)
        if solutions != 1:
            puzzle[row][col] = backup
            attempts -= 1
    return puzzle


def format_grid(grid: Grid) -> str:
    """Return a human-readable string representation of the grid."""

    lines = []
    for i, row in enumerate(grid):
        if i and i % 3 == 0:
            lines.append("------+-------+------")
        line = []
        for j, value in enumerate(row):
            if j and j % 3 == 0:
                line.append("|")
            line.append(str(value) if value != 0 else ".")
        lines.append(" ".join(line))
    return "\n".join(lines)


@dataclass
class SudokuPuzzle:
    puzzle: Grid
    solution: Grid

    def __str__(self) -> str:  # pragma: no cover - convenience method
        return f"Puzzle:\n{format_grid(self.puzzle)}\n\nSolution:\n{format_grid(self.solution)}"


def generate_puzzle(attempts: int = 5) -> SudokuPuzzle:
    """Generate a Sudoku puzzle with a unique solution."""

    solution = generate_solved_grid()
    puzzle = remove_numbers(solution, attempts=attempts)
    return SudokuPuzzle(puzzle=puzzle, solution=solution)


def main() -> None:  # pragma: no cover - CLI entry point
    puzzle = generate_puzzle()
    print("Sudoku generado:\n")
    print(format_grid(puzzle.puzzle))
    print("\nSolución:\n")
    print(format_grid(puzzle.solution))


if __name__ == "__main__":  # pragma: no cover
    main()

