# Strategy

Group queries by source and run heap-based Dijkstra once per distinct source. Repeated pairs share the same result, self-queries are answered immediately, and each search stops after all its requested targets have settled. A stamped distance array avoids clearing an array for every source. All edge weights and distances use exact integers; parallel and zero-weight edges are retained.

Dijkstra settles a node at its least distance because edge weights are nonnegative. Thus settled target distances are exact, and a target left unsettled when the heap empties is unreachable.

Local direct-process wall times including Python startup on this workspace (Python 3.12.3; seconds, not grader timings): random sparse 0.317, chain 0.135, fan-out 0.101, repeated pairs 0.115, ties 0.128, no edges 0.031, many sources 0.092, road grid 0.164. All matched an independent full-search implementation; 100 small randomized graphs also matched Floyd–Warshall. Grader hardware and Python 3.13 may differ.
