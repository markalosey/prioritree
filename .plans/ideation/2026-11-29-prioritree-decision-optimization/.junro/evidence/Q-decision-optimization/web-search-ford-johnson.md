# The web-search capture — the Ford-Johnson / merge-insertion query

**Provenance:** the coordinator's platform-web lane (the routed cure, FR-MEM-0007/0048's precedent), fired 2026-11-29 at the decision-optimization effort's research stage — the packet `research/method-census`'s internet leg. The raw search results preserved verbatim per the collaborator's ruling (2026-11-29: "the internet research with all raw findings is a critical component of provenance"). The preceding attempt named: the web tool's `research` op refused at its own field mapping (HTTP 422, the missing-input form) — the `search` lane the working form; the failed attempt itself provenance of the lane's shape.

**The query:** "Ford-Johnson merge-insertion sort worst-case number of comparisons table Knuth n=13 n=22 values"

## The raw results (as captured)

### 1. RangeVoting.org — answer to puzzle — Optimal median-finding and sorting algorithms
URL: https://rangevoting.org/PuzzMedianCnts.html
> Sorting: The "merge insertion" sorting algorithm discovered by Lester Ford Jr. & Selmer Johnson in 1959 (also explained in 5.3.1 of Knuth's book) is now known to have worst-case optimal comparison counts for each N≤13 although it is known not to be optimal when N=47 and 52 (since better algorithms are known in those two cases). Optimality for N≤11 is trivial because for those N the information-theoretic lower bound ⌈log2N!⌉ exactly equals the Ford-Johnson comparison count.

### 2. Ford-Johnson Algorithm: Sorting with the Fewest Comparisons Possible — Blog
URL: https://www.ilorez.dev/blog/ford-johnson-merge-insertion-sort
> (Table: comparisons for n=1..16, adapted from Knuth.) This shows: For n≤11, Ford–Johnson exactly matches the lower bound (optimal). For n=12..16, FJ is just 1 or 2 above the lower bound, still outperforming mergesort or binary-insertion. After n=22, its advantage slowly disappears. [...] Why not just use mergesort or insertion sort? Mergesort does ≈ n⌈log2 n⌉ − 2^⌈log2 n⌉ + 1 comparisons worst-case, and insertion sort ~ n(n−1)/2. For small lists (n≤20), Ford–Johnson can beat these. For example, to sort 16 elements: mergesort needs 49 comps, binary-insertion sort needs 49, but Ford–Johnson uses only 46 (just one above the info-theoretic 45).
> The table (n | lower bound ⌈log2(n!)⌉ | FJ worst-case | merge sort | binary insertion): 1|0|0|0|0 · 2|1|1|1|1 · 3|3|3|3|3 · 4|5|5|5|5 · 5|7|7|8|8 · 6|10|10|11|11 · 7|13|13|14|14 · 8|16|16|17|17 · 9|19|19|21|21 · 10|22|22|25|25 · 11|26|26|29|29 · 12|29|30|33|33 · **13|33|34|37|37** · 16|45|46|49|49 (the n=14/15 rows elided in the source's rendering)

### 3. eduKate Sengkang — How to Learn Ford–Johnson Merge-Insertion Sort
URL: https://edukatesengkang.com/2026/08/31/how-to-learn-ford-johnson-merge-insertion-sort-pairing-main-chains-jacobsthal-insertion-order-and-comparison-minimising-sorting
> For 13 items, later exhaustive work established that 33 comparisons are insufficient and merge-insertion uses 34, proving optimality at that size. More broadly, the exact minimum comparison count is a subtle research problem: Ford–Johnson is historically central, but later algorithms improve it for some input sizes.

### 4. GitHub — decidedlyso/merge-insertion-sort (a Clojure implementation)
URL: https://github.com/decidedlyso/merge-insertion-sort
> As derived in (Knuth 1968), the worst case comparisons for Merge Insertion Sort is: sum(k=1..N) of ⌈log2(3k/4)⌉. For comparison, worst case for binary-search-insertion is: sum(k=1..N) of ⌈log2(k)⌉. [...] Merge Insertion Sort's worst-case is equal to the information theoretic minimum, and thus optimal, for N = 1 to 11, 20 and 21. Via exhaustive search on computers, Merge Insertion Sort was proven optimal for N = 12 (Wells 1965); 13 (Kasai 1994); 14, 15, 22 (Peczarski 2004); 16, 17, 18 (Stober & Weiss 2023).
> The table (n=1..22): lower bound 0, 1, 3, 5, 7, 10, 13, 16, 19, 22, 26, 29, 33, 37, 41, 45, 49, 53, 57, 62, 66, 70; merge-insertion worst case 0, 1, 3, 5, 7, 10, 13, 16, 19, 22, 26, 30, **34**, 38, 42, 46, 50, 54, 58, 62, 66, 71.

### 5. The same repo's README.md (the table's second capture, cross-confirmed)
URL: https://github.com/decidedlyso/merge-insertion-sort/blob/master/README.md
> The same derivation and table as result 4, verbatim: the sum(k=1..N)⌈log2(3k/4)⌉ formula, the 22-column table, the optimality line (N=1..11, 20, 21 exact; the Wells/Kasai/Peczarski/Stober-Weiss proven cases).

## The capture's load-bearing readings (the census's citation, not the evidence itself)
- n=13: the information-theoretic bound 33, Ford-Johnson 34 (proven optimal — Kasai 1994), merge sort 37.
- FJ == the bound exactly at n≤11 (and 20-21); FJ not optimal at n=47/52.
- Merge sort's worst-case formula: n⌈log2 n⌉ − 2^⌈log2 n⌉ + 1.
