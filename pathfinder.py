"""
Project 2: USI Pathfinder -- starter.

Complete Graph, dijkstra, and campus_route below. See
Project 2 USI Pathfinder.pdf for the assignment requirements.
"""

import heapq
from typing import Dict, List, Optional, Set, Tuple

Node = str
Edge = Tuple[Node, Node, float]


class Graph:
    """Weighted, undirected graph as an adjacency list."""

    def __init__(self) -> None:
        self.adjacency: Dict[Node, List[Tuple[Node, float]]] = {}
        # Keep closed pairs separate so reopening an edge restores access
        # without rebuilding the adjacency list.
        self.closed_edges: Set[frozenset] = set()

    def add_node(self, node: Node) -> None:
        # TODO
        
        self.adjacency.setdefault(node, [])

    def add_edge(self, a: Node, b: Node, weight: float) -> None:
        """Add an undirected edge in both directions."""
        # TODO
        
        if weight < 0:
            raise ValueError("A negative weight occured. Dijkstra needs a nonnegative weight.")
        
        self.add_node(a)
        self.add_node(b)
        
        for src, dst in ((a, b), (b, a)):
            row = self.adjacency[src]
            for i, (nbr, _) in enumerate(row):
                if nbr == dst:
                    row[i] = (dst, weight)
                    break
                
            else:
                row.append((dst, weight))
            if a == b:
                break

    def close_edge(self, a: Node, b: Node) -> None:
        """Mark the edge between a and b as closed (does not remove it from adjacency)."""
        # TODO
        
        self.closed_edges.add(frozenset((a, b)))

    def reopen_edge(self, a: Node, b: Node) -> None:
        """Reopen the connection between a and b."""
        # TODO
        
        self.closed_edges.discard(frozenset((a, b)))

    def neighbors(self, node: Node) -> List[Tuple[Node, float]]:
        """Return (neighbor, weight) pairs for edges that are currently open."""
        # TODO
        
        return [(nbr, w) for nbr, w in self.adjacency.get(node, [])
                if frozenset((node, nbr)) not in self.closed_edges]


def dijkstra(graph: Graph, start: Node, end: Node) -> Optional[Tuple[float, List[Node]]]:
    """
    Dijkstra's algorithm using a min-priority queue (heapq). Return
    (total_travel_time, ordered_path) or None if `end` is unreachable
    from `start`. Must skip stale priority-queue entries -- a popped
    distance that no longer matches the current best-known distance
    for that node.
    """
    # TODO
    
    if start not in graph.adjacency or end not in graph.adjacency:
        return None
    if start == end:
        return (0, [start])
    
    dist: Dict[Node, float] = {start: 0}
    parent: Dict[Node, Optional[Node]] = {start: None}
    heap: List[Tuple[float, Node]] = [(0, start)]
    
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        if node == end:
            break
        for nbr, w in graph.neighbors(node):
            new_d = d + w
            if nbr not in dist or new_d < dist[nbr]:
                dist[nbr] = new_d
                parent[nbr] = node
                heapq.heappush(heap, (new_d, nbr))
                
    if end not in dist:
        return None
    
    path: List[Node] = []
    cur: Optional[Node] = end
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return (dist[end], path)


def campus_route(map_graph: Graph, src: Node, dest: Node) -> Optional[Tuple[float, List[Node]]]:
    """
    Primary entry point tying the graph and Dijkstra together. Given
    the current state of `map_graph` (including any active closures),
    return the shortest route from `src` to `dest`.
    """
    # TODO
    
    return dijkstra(map_graph, src, dest)
