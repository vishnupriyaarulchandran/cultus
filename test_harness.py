import time
from grid import Grid
from heuristics import manhattan, euclidean, chebyshev
from astar import astar

def run_test(grid_data, start, goal):
    """Run the A* algorithm with different heuristics and log results."""
    grid = Grid(grid_data)

    heuristics = {
        "Manhattan": manhattan,
        "Euclidean": euclidean,
        "Chebyshev": chebyshev
    }

    results = {}

    for name, h in heuristics.items():
        start_t = time.time()
        output = astar(grid, start, goal, h)
        end_t = time.time()

        results[name] = {
            "path": output["path"] if output else None,
            "expanded": output["expanded"] if output else None,
            "cost": output["cost"] if output else None,
            "time_ms": (end_t - start_t) * 1000
        }

    return results


# Example use:
if __name__ == "__main__":
    grid_data = [
        [1, 1, 1, -1, 2],
        [1, -1, 1,  1, 1],
        [1,  1, 1,  1, 1],
        [2,  1, -1, 1, 1]
    ]

    results = run_test(grid_data, start=(0, 0), goal=(3, 4))

    for h, data in results.items():
        print(f"\n=== {h} Heuristic ===")
        print("Path:", data["path"])
        print("Cost:", data["cost"])
        print("Nodes Expanded:", data["expanded"])
        print("Time (ms):", data["time_ms"])
