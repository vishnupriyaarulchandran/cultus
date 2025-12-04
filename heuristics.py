import math

def manhattan(a, b):
    """Manhattan distance heuristic."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def euclidean(a, b):
    """Euclidean distance heuristic."""
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

def chebyshev(a, b):
    """Chebyshev distance heuristic."""
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))
