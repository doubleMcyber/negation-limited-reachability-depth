# Prior work and scope

This file compares the [report](report/report.pdf) with the nearest published results we located, by statement, model and hypotheses. It follows the literature comparison of the independent review. Step numbers refer to the [proof](proofs/PROOF.md). Here $n$ counts graph vertices and $N$ counts input bits; for directed reachability $N=n^2$. Logarithms are binary.

The search covered general web and arXiv full-text queries with public mathematical terms (directed reachability, s-t connectivity, limited negations, negation budgets, monotone depth, circuit inversion, disjoint copies, boundary covers, one-sided distinguishing, transcript charging, layered products and unique paths), including preprints from December 2026. Some sources were available only as abstracts, indexed text or separate public documentation, as noted below. No equivalent reachability theorem surfaced in the material checked. Coverage and full-text access were incomplete, so **novelty is unknown**. This report makes no priority, record or first claims.

## The imported theorem

<a id="kw"></a>

Karchmer and Wigderson, [SIAM J. Discrete Math. 3 (1990) 255–265](https://doi.org/10.1137/0403021); conference version STOC 1988 ([author copy, §2](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/KW88/KW88.pdf#page=3) and [§4](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/KW88/KW88.pdf#page=7)). Section 2 uses binary AND and OR gates, literals at depth zero, and depth equal to one plus the maximum child depth. Theorem 2.2 is the monotone communication characterization. Corollaries 4.1 and 4.2 give monotone circuit depth $\Omega(\log^2 m)$ and monotone formula size $m^{\Omega(\log m)}$ for **undirected** $s$–$t$ connectivity on $m$ vertices, with no size or uniformity hypothesis.

The referee checked the import against the page-indexed author text and journal abstract. In step 2 the negative literals of the general model disappear in the monotone submodel. Feeding each undirected edge variable to both orientations, setting loops to zero and adding the direct edge with one OR turns a monotone circuit for $H_m$ of depth $r$ into one for undirected connectivity of depth $r+1$. Hence any sufficiently small constant $\gamma>0$ witnessing the published bound gives $\Delta(H_m)\ge\gamma\log^2 m-1$ for all large $m$. No numerical $\gamma$ is promised or required. The report does not reprove this theorem.

## Negations as a resource

| Source | Statement and hypotheses | Relation to this report |
|---|---|---|
| Raz and Wigderson, *Probabilistic communication complexity of Boolean relations*, [Theorem 4.1 and Corollary 4.1](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/RW89/RW89.pdf#page=25) | For undirected terminal connectivity, depth at most $\alpha\log n\log\ell$ forces $\Omega((n/\ell)^2)$ distinct negated input variables. Negations appear only at inputs. | A different resource. One internal NOT of an OR on many bits exposes all of them negatively after De Morgan expansion. |
| Markov, [J. ACM 5 (1958) 331–334](https://doi.org/10.1145/320941.320945), as stated for systems in [Jukna, Theorem 1.1](https://web.vu.lt/mif/s.jukna/ftp/last.pdf#page=2) | $\lceil\log(d+1)\rceil$ NOT gates are necessary and sufficient when $d$ is the maximum, over increasing chains, of the number of steps at which some output decreases. | Reachability is monotone ($d=0$), so the count alone gives no resource tradeoff. Inverting $N$ independent inputs has $d=N$. |
| Fischer, [MIT/LCS/TM-65, Theorems 14 and 16](https://publications.csail.mit.edu/lcs/pubs/pdf/MIT-LCS-TM-065.pdf), and Frankfurt lectures, [Theorems 4.3–4.5](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=20) | Any circuit can be simulated with $\lceil\log(N+1)\rceil$ NOT gates with polynomial overhead; the lectures bound the cost by twice the original plus $O(N^2\log^2N)$. | This controls size. The endpoint depth comparison uses simultaneous inversion below. |
| Beals, Nishino and Tanaka, [SIAM J. Comput. 27 (1998)](https://doi.org/10.1137/S0097539794275136) | Simultaneous inversion of $N$ bits with $\lceil\log(N+1)\rceil$ NOT gates, $O(N\log N)$ gates and depth $O(\log N)$. | Used in the endpoint deduction below. |
| Kardeş, [arXiv:2612.00464v1, Lemma 2.1, Theorem 2.3, Lemma 5.1, Theorem 5.2](https://arxiv.org/pdf/2612.00464#page=4) | Two recursive children plus a fresh seed; a first-NOT disagreement on the seed removes a NOT and keeps a child. An explicit monotone family in P needs at least $\log N-(4+\varepsilon)\log\log N$ NOT gates for polynomial size. | A size result. The review adapts its window construction to depth for a fixed additive saving (below). |

<a id="endpoint"></a>

### Endpoint deduction

This argument is from the independent review. It shows that the endpoint $\rho=2$ is out of reach of any method that does not also bound unrestricted circuits.

For $n$ a power of two, $n\ge4$, only $(n-2)(n-1)+1$ bits of $R_n$ matter (step 1). Inverting them simultaneously with Beals, Nishino and Tanaka costs at most $2\log n$ NOT gates and depth $O(\log n)$. From any depth-$D$ circuit with unrestricted negations, compute both polarities at every binary gate by dual AND/OR operations in parallel and swap the two wires at each NOT. With the initial inverter this uses depth $D+O(\log n)$. Hence a lower bound of order $\log^2 n$ at $\lfloor2\log n\rfloor$ NOT gates would imply the same order for circuits with no restriction on negations. For arbitrary $n$ restrict the graph to the largest power of two at most $n$, keeping both terminals; this loses at most one in $\log n$.

The review extends the conclusion to the budget $\lfloor2\log n\rfloor-c$ for each fixed integer $c\ge0$, using its own depth accounting of [Kardeş’s Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464#page=10): weight thresholds have binary monotone depth $O(\log N)$ by the centering and amplification of steps 21–23; for monotone $f$ with $f(0)=0$, the $r=\lceil N/w\rceil$ consecutive windows of width at most $w=2^{c+1}$ on positive input weights replace each negative literal by a monotone function squeezed between the two restrictions; at most $w$ nested levels cost $D+O(\log N)$ each in parallel; and for sufficiently large $N$ the $r-1$ internal window thresholds are inverted jointly with $\lceil\log r\rceil\le\lfloor\log N\rfloor-c$ NOT gates. The resulting depth is $O_c(D+\log N)$ with no size hypothesis. This gives no contradiction for a fixed $0<\rho<2$, where the saving grows in proportion to $\log n$.

## Transfers from monotone hardness

| Source | Statement and hypotheses | Relation to this report |
|---|---|---|
| Jukna, [Information Processing Letters 89 (2004), Lemma 2.2 and Theorem 2.1](https://web.vu.lt/mif/s.jukna/ftp/last.pdf#page=3) | Disjoint copies with **separate outputs** let one fix a first NOT and keep half the outputs, giving a monotone multi-output family with a $\log N-O(\log\log N)$ requirement for polynomial size. | The separate outputs make the restriction work. The report has one output. |
| Cruz, *A single-output reduction for circuits with few negations*, [ECCC TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) | States the size part of Proposition 1: for the OR of at least $2^q$ disjoint copies of $f$ with $f(0)=0$, a monotone circuit with at most $s+\max(q-1,0)$ binary gates. | Proposition 1 and steps 4–7 follow this repair. The OR balancing and the tree accounting follow directly from it, so no separate novelty is inferred for them. The review used the indexed report text; the live page was under maintenance. |
| Guo and Komargodski, [RANDOM 2015](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.850) | A size-$s$ formula with $t$ NOT occurrences becomes a circuit with $\log t+O(1)$ NOT gates and size $2s+O(t\log t)$; an application gives average-case formula lower bounds. | Unfolding a DAG can multiply $t$ without preserving the count of distinct NOT gates. |
| Rossman, [CCC 2015, Lemma 1.3 and Corollary 1.4](https://doi.org/10.4230/LIPIcs.CCC.2015.392) | For a balanced monotone function under a law satisfying the FKG lattice condition, advantage $\delta$ against monotone circuits transfers to advantage at most $(2^{q+1}-1)\delta$ with $q$ negations at the same size and depth. Gives an explicit function in monotone $\mathsf{SAC}^1$ that is hard on average under the uniform law for $\mathsf{NC}^1$ with $(1/2-\varepsilon)\log N$ negations. | Average-case and FKG-based. The report's hypothesis is a worst-case depth bound, its laws $P,Q$ (Lemma 5) need not satisfy FKG, a large negative gap is allowed, and its conclusion is a worst-case lower bound. |

Size bounds alone cannot force the depth bound: unfolding a depth-$D$ DAG gives size $O(2^D)$ but may duplicate NOT gates, and directed reachability already has polynomial-size monotone circuits (step 3), so a size route would need size $2^{\Omega(\log^2 n)}$.

<a id="boundary-cover"></a>

### Boundary covers give a shorter form of the charge

Amano and Maruoka, [SIAM J. Comput. 35 (2005)](https://doi.org/10.1137/S0097539701396959), prove superpolynomial size for a clique threshold function with at most $\lfloor(\log\log n)/6\rfloor$ NOT gates, using a cover of the edge boundary (their Theorem 3.2). Andrades, [arXiv:2611.41792v1](https://arxiv.org/pdf/2611.41792#page=3), restates the cover as Theorem 2.1 and, in §3 (Lemma 3.1, Claim 3.2), sums one-sided expectation differences at successive clique and Turán graph sizes and telescopes them; Theorem 1.1 gives superpolynomial size for half-clique with at most $(1/2)\log n-\log\log n-\omega(1)$ NOT gates.

The review gives the following direct deduction. For each NOT input $i$ include its signal under each of the $2^{i-1}$ settings of earlier NOT outputs, and include the output $C$ under each of the $2^q$ full settings. These $M=2^{q+1}-1$ signals are monotone of depth at most $D$. If $x\le y$ and $C(x)\ne C(y)$, choose the first differing NOT input under the common preceding setting, or the output under the common full setting. That signal rises and no signal falls, so the sum of all $M$ signals gains at least one. Step 25 applies term by term to this sum. This proves inequality (3) already under $\Delta(h)>D+A(b,\eta)$, without the $q+1$ levels of Lemma 4, and needs neither parity nor a comparison circuit. It is a close precedent for steps 16–26. It supplies no reachability schedule. The finite check `overlap.py` tests this cover on the two-NOT circuit of `game.py`.

## Ordered transcripts and distributions

| Source | Statement | Relation to this report |
|---|---|---|
| Sheshadri, [arXiv:2608.07611v2, §10, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) | Orders the pre-NOT bits and charges successive changes on an OR of $B$ disjoint copies. With one-sided size-$S$ gap $\eta$ and worst-case error $r$, $2^q\ge1+B(1-2r-\eta)$. The comparison uses the preceding negative prefix as a baseline. The [abstract](https://arxiv.org/abs/2608.07611) reports $\log N-2\log\log N-O_A(1)$ NOT gates at size $N^A$ for half-clique and an explicit monotone $\mathsf{NC}^2$ function. | Ordered transcript charge for size. The report's graph computes an OR only while the corresponding selectors are active, and dropping selectors can remove ones from a previous prefix, so step 25 charges every reset separately. |
| Nunley, [Hexagon preprint 2612.04373v1, §11 and §14](https://hexagonmath.org/pdf/2612.04373v1#page=18) | Gives exactly the odd comparisons $[2r+C\ge2i+1]$ for rank $r$, by freezing branch $i$ and a backward AND/OR recursion. Its equation (21) uses inputs above a baseline, and its [adaptive test in §14](https://hexagonmath.org/pdf/2612.04373v1#page=24) starts the next test above the preceding negative. | Same comparisons as steps 17–18. The baseline arguments do not justify the selector resets used here. |
| Artsemyeu, Hexagon preprint 2612.06086v1, [author abstract](https://hexagonmath.org/users/user_e78f3835-05a9-420b-96cf-e411bd586b3e) | Describes a pointwise signed sum with $2^q$ positive and $2^q-1$ negative monotone tests of size at most $S+q+1$. The full text was inaccessible to the review. | The counts agree with step 19. |
| Valiant, [random monotone majority formula](https://doi.org/10.1016/0196-6774(84)90016-6) | Random monotone formula for majority. | Steps 21–23 use amplification of this type, with explicit constants. |

Step 20 is finite minimax on pairs with a one-sided payoff. A size-based distributional converse with $q=0$ suggests a related one-sided criterion, but polynomial overhead in size gives no corresponding additive depth estimate, which is what step 36 needs.

<a id="geometry"></a>

## Geometric collections of unique paths

Assadi, Konrad, Naidu and Sundaresan, [arXiv:2312.13178v1, Definitions 4.3–4.6 and Lemma 4.7](https://arxiv.org/pdf/2312.13178#page=18), introduce collections that exclude mixed paths between a group's starts and ends, for a semi-streaming lower bound for maximal independent set. Their stated Proposition 4.5 takes lengths at most $2^{(\log n)^{1/4}}$. Their [Claim 4.8 and §4.3 construction](https://arxiv.org/pdf/2312.13178#page=21) admit a different parameter choice directly.

The review's application of that construction, outside the quoted proposition's range: take dimension $k$, $B=m^k$ and a common-norm set $V\subseteq[B]^k$ of size at least $B^{k-2}/k$. Group by an extrapolated origin $x\in[B]^k$, giving the group the lines $x+iv$ for $1\le i\le m+1$ and $v\in V$, with the $m$ states of step 28 at each position. With the two private selectors of $x$ open, a route from $x+v$ to $x+(m+1)w$ requires $v+u_1+\dots+u_m=(m+1)w$ with all vectors in $V$. Dotting with $w$, each term contributes at most $\|w\|^2$, with equality only for $w$, so the intended line is the only route. This gives at most $(2^{k+1}+4)m^{k^2+k+2}$ vertices and at least $m^{2k^2-2k}/k$ activations; for $k=6$, at least $m^{60}/6$ activations under the same $132\,m^{44}$ bound on vertices, compared with $m^{53}/36$ in step 34. Either suffices. Polynomial length therefore needs no new geometric principle. The source does not state a circuit lower bound or a schedule with separately charged selectors. The finite check `overlap.py` tests the origin grouping on 27 groups and six directions.

## What is taken and what is added

Taken from prior work: the monotone depth bound (Karchmer and Wigderson), the repair for disjoint copies (Cruz), the ordered comparison of NOT inputs (in the forms of Nunley and Sheshadri, and the boundary cover of Amano and Maruoka), the unique-path collections (Assadi, Konrad, Naidu and Sundaresan), and standard finite minimax and majority amplification.

Added by the proof, as a combination: a one-sided distributional inequality derived from worst-case monotone depth at additive $O(\log n)$ cost (Lemma 5 with the parameters of step 36), a charge for every block reset under independent product laws that covers selector resets (Lemma 6), and a reachability schedule with private selectors that reuses vertices for polynomially many forced switches (Lemma 7), together giving the depth bound of Theorem A for every fixed $0<\rho<2$.
