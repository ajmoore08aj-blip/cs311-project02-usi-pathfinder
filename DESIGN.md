![Component diagram: data, graph, routing and simulation](images/FinalDesignScreenshot.png)

Node        Building                (x,y)
BEC         Business & Engineering  (0,0)
SCI         Science Center          (2,1)
LIB         Library                 (4,2)
UC          University Center       (2,3)
RH1         Residence Hall 1        (0,4)
RH2         Residence Hall 2        (1,5)
REC         Rec and Fitness         (4,5)
PAC         Performance and Arts    (5,3)
PARK        Parking Garage          (6,1)
HP          Health Professions      (3,0)

Adjacency List:
Graph.adjacency is a dictionary that stores each node to a list of (neighbor, weight) tuples. This graph is undirected, so add_edge(a, b, w) stores a->(b, w) and b->(a, w). If an edge is added again, its weight is replaced so no duplicate entries are made.

Closure state:
Closures live in the Graph.closed_edges method, a set of frozenset({a, b}). Because a frozenset has no order, inversed sets with the same nodes create the same key. That is why one call closes both directions, and one reopen_edge reopens both. Closing an edge never messes with adjacency. neightbors(node) filters the stored list and returns a new list that only contains the open edges. Reopening an edge is just set removal, the base edges are never lost, so the closure check costs O(1) on average per edge.

Coordinates:
The (x,y) coordinates in WAYPOINTS mark where each waypoint sits on the map. They are used both for the diagram above and for display. The don't affect routing because travel time only comes from the edge weights.

Route requests and current closures:
campus_route(map_graph, src, dest) passes the graph to dijkstra. It doesn't keep a cache or copy of the graph. dijkstra creates a new dist, parent and heap records on each call. Thus, an earlier request doesn't leak state into the next. Each time a node is expanded, dijkstra calls graph.neighbors(node). This call reads closed_edges at that current moment, so that every search sees the current closures that effect them. Popped heap entries with distances larger than dist[node] are skipped. dist and parent change only when a shorter route is found. The search stops early once end is popped. The result is (cost, path) which returns the project's order. Each call returns a new path list, so earlier routes aren't changed after later closures. Unknown nodes and unreachable destinations return None. A known start == end returns (0, [start]).

Schedule format:
A schedule is an ordered list of waypoint names with at least three stops. The simulator routes each pair through campus_route. The leg costs are then added together and the leg paths are joined into the day's route. Between schedules 5 and 6, RunCampus.py calls close_edge("SCI", "UC"). It then reruns the earlier schedules to check if reroutes are needed, verifies that at least one needed to change, and then calls reopen_edge. RunCampus.py defines the exact schedule data and that file is not modified.