<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/decision-arithmetic

**Route:** prioritree-decision-optimization (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T15:26:51Z |
| 2 | report | keisan | 2026-11-29T15:53:21Z |
## Reported by keisan — 2026-11-29T15:53:21Z

# THE DECISION ARITHMETIC — the reduction table at n = 5 to 100 (keisan, 2026-11-29)

THE GROUND CITED AND RE-DERIVED: the coordinator's web-complement (research/method-census, the packet ledger; the rendered reports/research/method-census.md) and the three raw captures (.junro/evidence/Q-decision-optimization/ — the provenance) carry the sorting-theory ground truth; every load-bearing number below re-derived with the calculate instrument — every cell trace-carried in the form op(args)→result (the instrument's quotable trace line; stateless and deterministic — the same inputs return the same trace bytes).

## (0) THE CURRENT FORM at each n — C(n,2) × the effective per-pair minimum

| n | C(n,2) | floor form (×2: quorum 1, the floor's 2 classes) | quorum-3 form (×3, where declared) |
|---|---|---|---|
| 5 | combination(5,2)→10 | 20 | 30 |
| 10 | combination(10,2)→45 | 90 | 135 |
| 13 (the lived) | combination(13,2)→78 | multiply(78,2)→156 | multiply(78,3)→**234** — RUN-0008's declared shape; the record's lived **319** named beside |
| 25 | combination(25,2)→300 | 600 | 900 |
| 50 | combination(50,2)→1225 | 2450 | 3675 |
| 100 (the fence) | combination(100,2)→4950 | 9900 | 14850 |

## (1) THE TWO SEMANTICS PRICED APART (the load-bearing arithmetic)

**CERTIFYING THE ORDER:** the closure-trust extreme is the n−1 chain (subtract: 4, 9, 12, 24, 49, 99 — the transitive closure's license over a spanning chain licenses all C(n,2) relations); the adaptive-discovery cost — actually establishing the order from comparisons — is the sort's bound: ⌈log2(n!)⌉ = 7, 22, 33, 84, 215, 525; Ford-Johnson = 7, 22, 34, 86, 219, 534; merge sort = 8, 25, 37, 94, 237, 573.

**CERTIFYING EVERY PAIR'S WIN-RATE:** no reduction short of the pairs themselves — C(n,2) per class (10, 45, 78, 300, 1225, 4950); × the floor's 2 classes = the current form itself (divide 156/78→2.00 — the reduction ratio EXACTLY 2.0 at every n); ×3 = RUN-0008's 234 (234/78→3.00 exactly). **THE CURRENT FORM IS THE WIN-RATE SEMANTICS' OWN BOUND — the reduction potential lives entirely in the semantics choice.**

**The semantics' ratio:** C(n,2)/(n−1) = n/2 — divide(78,12)→6.5 at n=13; divide(4950,99)→50 at n=100. The two semantics differ by n/2 (6.5× lived, 50× fence).

**The inference-skip form (the design's own question):** the sort's bound + the sampled verification pairs at 2 classes each: count = sort_bound + 2s — FJ 34 + multiply(10,2)→20 = add(34,20)→54 at n=13 (s=10 illustration); 534 + 20 = 554 at n=100. **s is the design's own question** (the audit sample's size).

## (2) THE SORTING BOUNDS — the evidence cited, the instrument re-deriving

- **⌈log2(n!)⌉** (log-factorial → divide by log(2)→0.6931471805599453): n=5: 4.787492/0.693147→6.90689→**7**; n=10: 15.104413→21.79106→**22**; n=13: 22.552164→**32.53589→33** ✓ (the census's 33); n=25: 58.003605→83.68151→**84**; n=50: 148.477767→214.20814→**215**; n=100: 363.739376→**524.76499→525** ✓ (the census's 525).
- **Merge sort** (n⌈log2 n⌉ − 2^⌈log2 n⌉ + 1; the ceils proven by power: 2³=8≥5, 2⁴=16≥13, 2⁵=32≥25, 2⁶=64≥50, 2⁷=128≥100): 15−7→**8**; 40−15→**25**; 52−15→**37** ✓ (the table's n=13 merge 37); 125−31→**94**; 300−63→**237**; 700−127→**573** ✓ (the census's 573).
- **Ford-Johnson** — the Knuth formula Σ⌈log2(3k/4)⌉ (the evidence's GitHub capture, Knuth 1968) reproduces the evidence table EXACTLY at the instrument's literal-array sums: n=5: sum([0,1,2,2,2])→**7** ✓; n=10: sum([0,1,2,2,2,3,3,3,3,3])→**22** ✓; n=13: sum([0,1,2,2,2,3,3,3,3,3,4,4,4])→**34** ✓ (FJ proven optimal at 13 — Kasai 1994); n=22: sum([0,1,2,2,2,3,3,3,3,3,4×11,5])→**71** ✓ (the table's own edge — the license to extend). The extension (block sums; the block edges at 2^{m+2}/3: divide 16/3→5.33, 32/3→10.67, 64/3→21.33, 128/3→42.67, 256/3→85.33, 512/3→170.67): n=25: sum([0,1,6,15,44,20])→**86**; n=50: sum([0,1,6,15,44,105,48])→**219**; n=100: sum([0,1,6,15,44,105,258,105])→**534**. The dispatch's "n=100 → 558?" ANSWERED: **534**.

## (3) ELO/BRADLEY-TERRY — the honest bound, never faked

The evidence's finding carried whole (Jamieson-Nowak-Sexton, Annals of Statistics 2019): **parametric assumptions do NOT reduce the sample complexity of ranking** — the certified floor stays the sort's bound; the sample complexity is distribution-dependent (a function of the unknown gaps). The per-pair certification count at ~95%: q(Δ̂) = z²/(4Δ̂²) = divide(power(1.96,2)→3.8416, 4)→0.9604 / Δ̂²: **q(0.4) = 0.9604/0.16→6.00→6; q(0.25) = 0.9604/0.0625→15.37→16; q(0.1) = 0.9604/0.01→96.04→96.**

**THE CONSERVATIVE MULTIPLE OF n NAMED HONESTLY: 16(n−1) at the Δ̂=0.25 gap** (the 75/25 pair — named AT its gap, never as a universal bound): multiply(16, n−1)→ **64, 144, 192, 384, 784, 1584**. The flanks: well-separated Δ̂=0.4: 6(n−1) = 72 (n=13) / 594 (n=100); dense Δ̂=0.1: 96(n−1) = **1152 / 9504**. The honest arithmetic: the BT certified chain LOSES to the sort at matched confidence — divide(192,34)→5.65× FJ at n=13; divide(1584,534)→2.97× at n=100; the dense flank EXCEEDS the passive form at the lived scale (divide(1152,156)→7.38× the current form) and approaches it at the fence (divide(9504,9900)→0.96). The shoestring line (PARWiS, OARS 2021): c·n at c=2-3 buys only the TOP-1 winner, never the full ranking.

## (4) ADAPTIVE/ACTIVE — the same floor, the earn against the schedule

The information-theoretic floor is the SAME as sorting (⌈log2 n!⌉ — the adaptivity's earn is against the non-adaptive schedule, not the bound; the AR algorithm near-optimal up to log factors WITHOUT parametric assumptions — the evidence). The gap-dependent earn priced: well-separated → approaches the sort's bound (the reduction vs the current form = the ⌈log2 n!⌉ ratios below); dense → approaches the passive form (the earn ratio → 1.0). The earn range at each n: [1.0, the sort-bound ratio].

## (5) SWISS — ~n/2 × log2(n), verified at n=13 and n=100

The continuous form (multiply(n/2, log2 n); log2 traced: log(13)/log(2)→3.70044, log(100)/log(2)→6.64386): 5.80, 16.61, **24.05** ✓, 58.05, 141.10, **332.19** ✓. The round form ⌊n/2⌋×⌈log2 n⌉: **6, 20, 24, 60, 150, 350**. THE HONESTY LINE: Swiss's 24 at n=13 sits BELOW the sort's bound (33) precisely because it certifies nothing — a plausible top-finish order with pairing luck, not a certified total order.

## (6) EARLY STOPPING — the current form minus the settled pairs; the criterion's cost named

The range per class [n−1, C(n,2)] depending on the criterion. At the floor's form [2(n−1), 2C(n,2)]: **[8,20], [18,90], [24,156], [48,600], [98,2450], [198,9900]**; at the quorum-3 form [3(n−1), 3C(n,2)]: multiply(12,3)→36 to 234 at n=13; multiply(99,3)→297 to 14850 at n=100. THE CRITERION'S COST: the chain-trust criterion (closure settles the un-asked pairs free) lands at n−1; the per-pair-quorum criterion (nothing settles free) lands at C(n,2); and the Kraft line (the evidence's load-bearing reading): the average-case bound equals the worst-case class — **no criterion beats the ⌈log2 n!⌉ class in expectation.**

## (7) THE REDUCTION TABLE — the current form (the floor's ×2 form) vs each method, every ratio a divide trace

| method \ n | 5 | 10 | 13 | 25 | 50 | 100 |
|---|---|---|---|---|---|---|
| n−1 chain (ORDER, trust) | 5.00 | 10.00 | **13.00** | 25.00 | 50.00 | **100.00** (= n exactly, every n) |
| ⌈log2 n!⌉ (the bound) | 2.86 | 4.09 | **4.73** | 7.14 | 11.40 | **18.86** |
| Ford-Johnson | 2.86 | 4.09 | **4.59** | 6.98 | 11.19 | **18.54** |
| merge sort | 2.50 | 3.60 | **4.22** | 6.38 | 10.34 | **17.28** |
| Swiss (round form) | 3.33 | 4.50 | **6.50** | 10.00 | 16.33 | **28.29** |
| BT 16(n−1) @Δ̂=0.25 | 0.31 | 0.63 | **0.81** | 1.56 | 3.13 | **6.25** |
| WIN-RATE floor C(n,2) | 2.00 | 2.00 | **2.00** | 2.00 | 2.00 | **2.00** (exactly — no reduction) |

**THE RUN-0008 COLUMN (n=13, the quorum-3 form 234; the lived 319 beside):** 234/12→19.5 (chain); /33→7.09 (bound); /34→6.88 (FJ); /37→6.32 (merge); /24→9.75 (Swiss); /192→1.22 (BT); /78→3.00 exactly (win-rate floor). The lived 319: /12→26.58; /33→9.67; /34→9.38; /37→8.62; /24→13.29; /192→1.66; /78→4.09.

## (8) THE FLOOR'S MULTIPLIER at both forms

- **THE ASSUME-COUNTED FORM: ×2 the method's count** (the floor demands both classes on every comparison): multiply(34,2)→**68** (FJ, n=13); multiply(33,2)→**66** (the bound, n=13); multiply(534,2)→**1068** (FJ, n=100); multiply(525,2)→**1050** (the bound, n=100). The floor-adjusted reductions: divide(156,68)→**2.29** (n=13); divide(9900,1068)→**9.27** (n=100); the quorum-3 form: divide(234,68)→**3.44**.
- **THE VERIFY-SAMPLED FORM: the method's count + the sampled pairs' 2** (the method's single-class schedule + the both-classes corroboration audit on s sampled pairs): count = m + 2s — add(34, multiply(10,2)→20)→**54** at s=10 (n=13); add(534,20)→**554** (n=100). The verify-sampled reductions: divide(156,54)→**2.89** (n=13); divide(9900,554)→**17.87** (n=100); the quorum-3 form: divide(234,54)→**4.33**. **s IS THE DESIGN'S OWN QUESTION** (the audit's size — the assume-vs-verify ruling the design stage's own earn).

## (9) THE LOAD-BEARING FINDINGS

1. **The reduction lives in the semantics, not the schedule:** the ORDER is certifiable at 33-37 comparisons at n=13 (4.2-4.7× the current form); every pair's WIN-RATE demands the pairs themselves (the ratio exactly 2.0 — the current form IS that bound). The two semantics differ by n/2: 6.5× at the lived n, 50× at the fence.
2. **The certified-order reduction at the fence:** 17.28-18.86× raw; the floor-adjusted honest form 9.27× (assume-counted FJ) to 17.87× (verify-sampled, s=10).
3. **The parametric lane buys nothing** (the evidence's finding, arithmetic-named): 2.97-5.65× the sort's count at matched confidence; sub-1.0 reduction vs the current form at every lived n (0.31-0.81 at Δ̂=0.25) — the BT lane only opens at the fence (6.25×) or at wide gaps.
4. **The floor's multiplier prices every honest comparison:** no raw bound faces the floored current form without the ×2 (assume-counted) or the +2s (verify-sampled) adjustment.
5. **The dispatch's open number answered:** FJ(100) = 534 (the Knuth formula, licensed at four evidence-table points: 7/22/34/71).

THE HONEST LIMITS: the traces are the provenance (the calculate instrument, ~130 trace lines this session; every cell above carries its op(args)→result form); the FJ extension beyond the table rides the formula licensed at n=5/10/13/22; the BT multiple is named AT its gap, never faked as universal; the lived 319 is the record's own datum (RUN-0008), its ratios traced here; the Elo/BT and adaptive lanes' honest bounds are gap-dependent — no fixed count below the sort's bound is honestly nameable, and this report does not name one.
