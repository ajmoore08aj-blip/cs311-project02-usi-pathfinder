Definitions:
V is the number of vertices (waypoints) and E is the number of undirected edges. The supplied map has V = 10 and E = 16.

Why an adjacency list:
The campus map is sparse with each building only conecting to a few others, so E is a lot smaller than V^2. An adjacency list stores only the edges that exist. This lets Dijkstra loop over a node's neighbors in time proportional to the node's degree. An adjacency matrix would use V^2 cells, most of which are empty, and would need O(V) work per node to find its neighbors.

Why a min-heap:
Dijkstra needs the unvisited node with the smallest known distance. With heapq, push or pops cost O(log n). A linear scan at minimum costs O(V) per setp, with an overall cost of O(V^2). When a shorter route is discovered, the code pushes a new entry instead of altering the old one. The outdated (stale) entry is skipped when its popped. This approach works because heapq has no decrease-key operation.

Space to store the graph:
O(V + E). The dictionary holds one key per vertex. Each undirected edge is stored twice, once in each endpoint's list, giving 2E entries. closed_edges holds at most E entries. The total is O(V + E).

Time to find one route:
O((V + E)log V). Every vertex is expanded at most once, because stale pops are discared in O(1). Every directed edge (2E in total) is relaxed at most once, and a successful relaxation pushes one heap entry. The heap therefore holds at most O(E) entries, and each push or pop costs O(log E) = O(log V), since E <= V^2. neighbors() checks each edge against the closure set in O(1) on average, so closures add no cost. Rebuilding the path at the end takes O(V). The total is O((V + E)log V), which is O(E log V) for a connected campus. Each search also uses O(V + E) extra space for dist, parent and the heap.