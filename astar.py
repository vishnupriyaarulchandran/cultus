import heapq

class Node:
    def __init__(self, position, g=0, h=0, parent=None):
        self.position = position   # (row, col)
        self.g = g                 # cost so far
        self.h = h                 # heuristic cost
        self.f = g + h             # total
        self.parent = parent

    def __lt__(self, other):
        return self.f < other.f


def reconstruct_path(node):
    """Reconstruct the path from the goal to the start."""
    path = []
    while node:
        path.append(node.position)
        node = node.parent
    return path[::-1]


def astar(grid, start, goal, heuristic):
    """
    A* implementation on a weighted grid.
    heuristic: function taking (node_position, goal_position)
    """
    open_set = []
    heapq.heappush(open_set, Node(start, g=0, h=0, parent=None))

    closed = set()
    g_score = {start: 0}

    expanded_nodes = 0

    while open_set:
        current = heapq.heappop(open_set)
        expanded_nodes += 1

        if current.position == goal:
            # Return path & stats
            return {
                "path": reconstruct_path(current),
                "expanded": expanded_nodes,
                "cost": current.g
            }

        closed.add(current.position)

        for nr, nc in grid.get_neighbors(*current.position):
            if (nr, nc) in closed:
                continue

            tentative_g = current.g + grid.cost(nr, nc)

            if (nr, nc) not in g_score or tentative_g < g_score[(nr, nc)]:
                g_score[(nr, nc)] = tentative_g
                h = heuristic((nr, nc), goal)
                node = Node((nr, nc), g=tentative_g, h=h, parent=current)
                heapq.heappush(open_set, node)

    return None  # no path found
