# The web-search capture — the active ranking / noisy comparisons query

**Provenance:** the coordinator's platform-web lane, fired 2026-11-29 at the decision-optimization effort's research stage — the packet `research/method-census`'s internet leg, the raw capture preserved per the collaborator's provenance ruling.

**The query:** "active ranking from noisy pairwise comparisons sample complexity dueling bandits Bradley-Terry stopping rule"

## The raw results (as captured)

### 1. arXiv 1606.08842v1 — Active Ranking from Pairwise Comparisons and the Futility of Parametric Assumptions
URL: https://www.arxiv.org/pdf/1606.08842v1
> [...] on the pairwise comparison probabilities, such as those arising from the Bradley-Terry-Luce (BTL) and Thurstone parametric models. There is a long standing debate on whether such assumptions are reasonable [...] The primary motivation for such assumptions is to leverage the specific parametric structure to enable a (possibly significant) reduction in the sample complexity. In this paper we show that, perhaps [...] in recovering the ranking with a sample complexity that is optimal up to logarithmic factors. We furthermore proved that this algorithm remains optimal when imposing common parametric assumptions such as the popular BTL or Thurstone models. Finally, we show that, perhaps surprisingly, imposing common parametric assumptions does not reduce the sample complexity of ranking. [...] When cast in the multi-armed bandit setting, the setting of pairwise comparisons is often referred to as that of "dueling bandits". Prior works in this setting [Yue+12; Jam+15; Urv+13] address the problem of finding the best arm from noisy comparisons between arms.

### 2. NSF PAR — the same paper's archived form
URL: https://par.nsf.gov/servlets/purl/10144049
> [...] up to a logarithmic factor. [...] By comparing this guarantee to the passive sample complexity [...] we can understand when active strategies do or do not lead to substantial gains. [...] comparing item i to a distinct item chosen from the n − 1 alternatives can be modeled as drawing a Bernoulli random variable [...] Theorem 1 in [the SAVAGE reference] applies to a generic elimination algorithm particularized to the dueling bandit problem [...] However, the dependency of Theorem 1 on the gaps is by a logarithmic factor better than [...]

### 3. arXiv 1606.08842v2 (HTML) — Active Ranking from Pairwise Comparisons and when Parametric Assumptions Don't Help
URL: https://arxiv.org/html/1606.08842v2
> Concrete examples of parametric assumptions include the Bradley-Terry-Luce (BTL) and Thurstone parametric models. [...] The recent work [Szö+15] assumes the Bradley-Terry-Luce (BTL) parametric model, and considers the problem of finding the top item and the full ranking in an active setup. In the stochastic regime, for certain underlying distributions, the corresponding results [Szö+15, Theorems 3 and 4] are close to what our more general result implies. [...] partial or total ranking from a certain number of comparisons, which we refer to as the sample complexity. We show that the sample complexity is a function of the (unknown) scores, and therefore distribution-dependent. Conversely, we prove distribution-dependent lower bounds that are matching up to logarithmic factors, thereby showing that the algorithm is near-optimal in the number of comparisons.

### 4. OARS Workshop 2021 (Sheth et al.) — PARWiS: Pairwise Active Recovery of Winner under a Shoestring budget
URL: https://oars-workshop.github.io/2021/Sheth.pdf
> (say c·n for a small c such as 2 or 3) where the usual sample complexity bounds for winner recovery become useless. We focus on the Bradley-Terry-Luce model for noisy comparisons and propose PARWiS, a novel algorithm for Pairwise Active Recovery of Winner under a Shoestring budget. Our algorithm is based on an active version of a spectral ranking procedure combined with a pair selection procedure. [...] While several algorithms have been proposed to recover the winner at the top from noisy pairwise-comparisons under the BTL model, they typically require a sample complexity that is O(n) or O(n log log n) with large constants hiding inside the order notation. These constants are problem specific in that they depend on the BTL scores of these items and are usually inevitable for a high confidence winner [...]

### 5. Project Euclid — the Annals of Statistics published version
URL: https://projecteuclid.org/journals/annals-of-statistics/volume-47/issue-6/Active-ranking-from-pairwise-comparisons-and-when-parametric-assumptions-do/10.1214/18-AOS1772.pdf
> [...] a standard multi-armed bandit algorithm can be applied which in turn is known to achieve the sample complexity (3.6a). Again for the special case of top-1 identification, part (b) of Theorem 1 recovers [...] the problem of finding the item with the largest score. [...] ACTIVE RANKING FROM PAIRWISE COMPARISONS [...] the empirical sample complexity of the AR, PLPAC, and BTMB algorithms applied to the BTL model [...] as a function of Mmax := maxi,j Mij.

## The capture's load-bearing readings
- Jamieson-Nowak(-Sexton), Annals of Statistics 2019: **parametric assumptions (BTL/Thurstone) do NOT reduce ranking's sample complexity** — the active algorithm near-optimal (matching bounds up to log factors) without any parametric assumption.
- The sample complexity is **distribution-dependent** (a function of the unknown scores/gaps) — items nearly tied demand more comparisons; the adaptive earn is gap-dependent (well-separated rankings adapt fast; dense ones approach the passive bound).
- PARWiS (the shoestring line): at ~c·n tiny budgets the usual winner-recovery bounds fail; a pairwise-active spectral form recovers the **top-1 winner** — the top-1-only lane distinct from the full-ranking lane.
- The dueling-bandits framing (Yue+12, Jam+15, Urv+13); the SAVAGE elimination form.
