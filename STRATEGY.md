# Strategy

Kruskal's algorithm over exact Python integers (weights reach 2^62-1 and the
total can pass 2^63, so no float or fixed-width-int is used anywhere):

- Parse the whole file as bytes and split once with `map(int, ...)`, which
  runs in C and handles the 19-digit weights exactly.
- Build `(weight, u, v)` tuples with three strided slices of the flat integer
  list (`data[4::3]`, `data[2::3]`, `data[3::3]`) and sort them; tuple order
  puts the weight first, so edges come out cheapest-first.
- Union-find with iterative path halving and union by rank — no recursion, so
  a 49,800-vertex chain cannot hit the recursion limit. Loops (`u == v`) are
  rejected naturally because both ends share a root.
- Stop as soon as `n - 1` edges are taken; if the edges run out first, the
  graph is disconnected and the answer is `-1` (a one-vertex graph answers 0).

Correctness: Kruskal's cut property — repeatedly adding the cheapest edge
that joins two different components yields a minimum spanning tree, and the
answer is independent of tie-breaking among equal weights.

Timing (this machine): the p1-practice case (17,600 vertices, 50,600 edges)
runs in about 0.07 s including interpreter start. The server's caps are
1-1.5 s per public case and about 1.05-1.28 s per hidden case.
