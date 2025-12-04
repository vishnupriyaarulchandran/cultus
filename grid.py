from typing import List, Tuple

class Grid:
    """
    Represents a 2D grid with weighted terrain.
    0 = free cell with cost 1
    Any positive value = terrain movement cost
    -1 = obstacle / blocked
    """

    def __init__(self, grid: List[List[int]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])

    def in_bounds(self, r: int, c: int) -> bool:
        """Check if the position is within the grid boundaries."""
        return 0 <= r < self.rows and 0 <= c < self.cols

    def is_blocked(self, r: int, c: int) -> bool:
        """Check if the cell is an obstacle."""
        return self.grid[r][c] == -1

    def cost(self, r: int, c: int) -> float:
        """Return movement cost (minimum = 1)."""
        if self.grid[r][c] <= 0:
            return 1  # default cost for normal cells
        return self.grid[r][c]

    def get_neighbors(self, r: int, c: int) -> List[Tuple[int, int]]:
        """Get the neighbors of a cell (up, down, left, right, diagonals)."""
        directions = [
            (-1, 0), (1, 0), (0, -1), (0, 1),         # Up Down Left Right
            (-1, -1), (-1, 1), (1, -1), (1, 1)       # Diagonals
        ]

        neighbors = []
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if self.in_bounds(nr, nc) and not self.is_blocked(nr, nc):
                neighbors.append((nr, nc))
        return neighbors
