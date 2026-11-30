# The web-search capture — the information-theoretic sorting bound query

**Provenance:** the coordinator's platform-web lane, fired 2026-11-29 at the decision-optimization effort's research stage — the packet `research/method-census`'s internet leg, the raw capture preserved per the collaborator's provenance ruling.

**The query:** "minimum comparisons to sort n elements log2(n!) information-theoretic lower bound exact values n=13 n=100"

## The raw results (as captured)

### 1. Senior Stack — Lower Bounds and Adversary Arguments (interview questions)
URL: https://senior-stack.uz/Roadmap/Data/datastructures-and-algorithms/06-algorithmic-complexity/09-lower-bounds-and-adversary-arguments/interview
> Information-theoretic argument [...] A comparison-based [...] decision tree [...] h ≥ log₂(n!) = Θ(n log n); log₂(n!) is? Θ(n log₂ n) (Stirling: n log₂ n − Θ(n)); Min comparisons for max? n − 1; Min comparisons for max AND min? ⌈3n/2⌉ − 2 (pairing trick); Min comparisons for 2nd-largest? n + ⌈log₂ n⌉ − 2 (tournament); [...] sorting has L = n! answers ⇒ h ≥ log₂(n!).

### 2. Fermi — Comparison-Based Sorting Lower Bounds
URL: https://fermi.ai/wiki/cs-algo-lower-bounds-sorting
> log2(n!) and n·log2 n grow at the same asymptotic rate — their ratio tends to 1 [...] the actual number of comparisons made by Merge Sort sits between the information-theoretic minimum ⌈log2(n!)⌉ and the cruder n·log2 n estimate [...] The worked table (n | n! | log2(n!) exact | n·log2 n | merge sort worst-case ≈ n⌈log2 n⌉−n+1): 4|24|4.585|8.0|5 · 8|40320|15.30|24.0|17 · 16|2.09×10¹³|44.25|64.0|49 · 32|2.63×10³⁵|117.7|160.0|129 · 1000|≈4.02×10²⁵⁶⁷|8529.3|9965.8|≈8977.

### 3. Fermi — The Comparison-Sort Lower Bound
URL: https://fermi.ai/wiki/cs-algo-comparison-sort-lower-bound
> It models any comparison-based sorting algorithm as a binary tree of decisions. It counts how many distinct outcomes such a tree must be able to distinguish. There are n! possible orderings [...] Each comparison can only split the possibilities roughly in half [...] It must be at least log2(n!)=Θ(n log n) levels deep. [...] distinguishing among n! equally-plausible outcomes requires at least log2(n!) bits of information, and since each comparison supplies at most one bit [...] the average number of comparisons is bounded below by the average depth of leaves in the decision tree, weighted uniformly. Basic information theory (via the Kraft inequality) shows that a tree with n! leaves has average leaf depth at least log2(n!).

### 4. Quora — the proof that a comparison sort needs at least n log n
URL: https://www.quora.com/What-is-the-proof-that-a-comparison-based-sorting-algorithm-must-make-at-least-n-log-n-comparisons
> Stirling (precise): n! = sqrt(2πn)(n/e)^n(1+o(1)), so log2(n!) = n log2 n − Θ(n). Simpler bound: for n ≥ 1, n! ≥ (n/2)^(n/2) (the product of the largest n/2 terms ≥ n/2 each), so log2(n!) ≥ (n/2)log2(n/2) = Ω(n log n). [...] Therefore the worst-case number of comparisons h satisfies h ≥ log2(n!) = Ω(n log n). [...] the expected number of comparisons over a uniform random permutation is at least log2(n!) = Θ(n log n) as well.

### 5. TIRA (Aalto's DS&A course) — Sorting lower bound
URL: https://tira.mooc.fi/spring-2026/sorting-lowerbound
> Initially, there are n! possible orders, and after each comparison, at least half of the orders might remain possible. Thus the algorithm may need at least log2(n!) comparisons before it has enough information to complete the sorting. [...] log2(n!) = log2(1)+log2(2)+...+log2(n) ≥ (n/2)log2(n/2), which means that the algorithm may need at least O(n log n) comparisons. [...] Notice that sorting can be done more efficiently if the type of elements is restricted (counting sort O(n)) — outside the comparison model.

## The capture's load-bearing readings
- The bound's argument whole: the decision tree, the n! leaves, the one-bit-per-comparison.
- The average-case bound equals the worst-case class (Kraft) — early stopping cannot beat the class in expectation.
- Merge sort's near-achieving form (the table's merge column vs the exact log2(n!) column).
