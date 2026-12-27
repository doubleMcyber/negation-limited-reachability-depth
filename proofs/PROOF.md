# Quadratic-logarithmic depth for directed reachability with at most $\rho\log_2 n$ negations for fixed $0<\rho<2$

Preliminary technical report, version 0.1.0. Marlon Moenius, Stanford University. 27 December 2026.

[PDF](../report/report.pdf) · [LaTeX source](../report/report.tex) · [Display crosswalk](CROSSWALK.md) · [Prior work](../PRIORART.md) · [Finite checks](../checks/README.md)

This Markdown edition has the same sections, statements and step numbers as the PDF. Steps 1 to 37 keep the numbering of the reviewed proof. All logarithms without a base are binary.

**Abstract.** We study circuits of binary AND, binary OR and unary NOT gates with unbounded fan-out and arbitrary sharing, in a negation-limited model. Every NOT gate counts once, including NOT gates applied directly to inputs, and there are no free negated literals. For every fixed $0<\rho<2$ there is $c_\rho>0$ such that, for all sufficiently large $n$, every such circuit that computes exact directed reachability from vertex 1 to vertex $n$ on all $n^2$ adjacency bits with at most $\lfloor\rho\log n\rfloor$ NOT gates has depth at least $c_\rho\log^2 n$. There is no bound on circuit size. For $\rho=11/10$ one can take $c_\rho=\gamma/(8\cdot44^2)$, where $\gamma$ is the constant in the monotone depth lower bound of Karchmer and Wigderson for undirected connectivity, the only external hardness input. A depth bound of this order at the endpoint $\lfloor2\log n\rfloor$ would imply the same depth bound for circuits with no restriction on negations, so the result entails no separation of complexity classes. The proof combines an ordered comparison of the inputs to the NOT gates, a one-sided distributional consequence of worst-case monotone depth, and a reachability construction that reuses vertices across many independent instances under private selectors.

## 1. Model and results

<a id="model"></a>

A circuit is one output of a finite Boolean directed acyclic graph. Its gates are binary AND, binary OR and unary NOT. Fan-out is unbounded and gates may be shared arbitrarily. Positive raw inputs and the constants 0 and 1 have depth zero. Each gate adds one level, so depth is the largest number of gates on an input-output path. The NOT count $q$ is the number of distinct NOT gates, each counted once regardless of its fan-out. A NOT applied directly to an input counts like any other. No complemented input or wire is available for free. The circuit must give the correct answer on every input; there is no size bound.

Let $R_n$ be directed reachability on $n$ vertices: the input is the full adjacency matrix, $N=n^2$ bits including loops, and the output is 1 exactly when there is a directed path from vertex 1 to vertex $n$.

<a id="thm-main"></a>

**Theorem A (main theorem).** For every fixed $0<\rho<2$ there are $c_\rho>0$ and $n_\rho$ such that for every $n\ge n_\rho$, every circuit in the above model that computes $R_n$ exactly on all $n^2$ adjacency bits with at most $\lfloor\rho\log n\rfloor$ NOT gates has depth at least $c_\rho\log^2 n$. For $\rho=11/10$ one may take $k=6$ and $c_\rho=\gamma/(8\cdot44^2)=\gamma/15488$, with $\gamma$ from [step 2](#eq-import).

The proof of Theorem A uses the chain 1–2, 16–18, 20–26, 27–33, 34–37. Step 19 is an interpretation. Steps 3 to 15 are secondary results and comparisons and supply no hypothesis to the main chain.

**Secondary results.** [Proposition 1](#prop-1) reduces an OR of at least $2^q$ independent copies of a function with $f(0)=0$, computed with $q$ shared NOT gates, to a monotone circuit with a small additive depth loss. [Corollary 2](#cor-2) applies it to $R_n$ and gives depth $\Omega_\delta(\log^2 n)$ when $q\le(1-\delta)\log n$ for fixed $0<\delta<1$. [Proposition 3](#prop-3) shows that this disjunction transfer cannot be pushed further by a fixed monotone embedding as in step 15: the transfer stops at a fixed fractional slack below $\log n$ NOT gates. This is a limitation of the disjunction method, not of Theorem A.

**Scope.** Theorem A is a worst-case statement about exact computation. The one-sided distributional inequality of [Lemma 5](#lem-5) is a step in the proof. It is not an average-case lower bound for the circuit, and the report claims none. The constants depend on the gap $2-\rho$. A depth bound of order $\log^2 n$ with $\lfloor2\log n\rfloor$ NOT gates would imply the same bound for circuits with no restriction on negations (§10). Theorem A therefore implies no lower bound for unrestricted circuits and no separation of complexity classes.

**What comes from prior work.** The only external hardness input is the monotone depth bound of Karchmer and Wigderson [KW] for undirected connectivity, used without reproof. The comparison of ordered NOT inputs in §5 is a threshold form of ordered transcript arguments in prior work [Sh, Nu], and the boundary-cover method of Amano and Maruoka [AM] gives a shorter form of the charge in §7 (see §11). The repair argument of §3 follows Cruz [Cr], who already states the size part of Proposition 1. The geometric collections of unique paths used in §8 come from Assadi, Konrad, Naidu and Sundaresan [AKNS]. Finite minimax and majority amplification are standard. What the proof adds is a combination of these parts for depth in the worst-case exact setting: a one-sided distributional inequality derived from worst-case monotone depth at an additive $O(\log n)$ cost for the parameters of step 36, a charge paid separately for every selector reset under independent product laws, and a reachability schedule with private selectors that reuses vertices for polynomially many forced switches, with an exponent ratio tending to 2. The independent review found close precedents for the charging argument and for the geometric construction. §11 and [PRIORART.md](../PRIORART.md) give the comparisons.

**Status.** See §13 for the review and its limits.

## 2. Definitions and the imported theorem

1. <a id="step-1"></a>Let $H_m$ be the following function on $m$ vertices with source $s$ and sink $t$. Only the arcs $s\to i$, $i\to t$ and $i\to j$ for distinct internal vertices $i,j$ are inputs. With $p=m-2$ internal vertices there are $p+p+p(p-1)=p(p+1)$ such arcs, and $H_m=1$ when they contain an $s$–$t$ path. Any accepting walk in a directed graph shortens to a simple path, which uses no loop, no arc into $s$ and no arc out of $t$. Hence $R_m$ is $H_m$ OR the direct arc $s\to t$.
2. <a id="eq-import"></a>Write $\Delta(f)$ for the minimum depth of a binary monotone circuit (AND and OR gates, constants and repeated positive inputs at depth zero) computing $f$. Undirected $s$–$t$ connectivity on $m$ vertices reduces to $H_m$ without extra depth beyond one OR: given a monotone circuit for $H_m$ of depth $r$, restore the direct edge with one binary OR, feed each undirected edge variable to both orientations and set loops to zero. This computes undirected terminal connectivity at depth at most $r+1$. Karchmer and Wigderson [KW, Corollary 4.1] prove that undirected $s$–$t$ connectivity on $m$ vertices requires monotone depth $\Omega(\log^2 m)$, in the model of binary AND and OR gates with literals at depth zero, with no uniformity or size hypothesis. Their Corollary 4.2 gives monotone formula size $m^{\Omega(\log m)}$. This lower bound also holds for $H_m$, since the extra OR adds only one gate and one leaf. Hence there are an absolute constant $\gamma>0$ and $m_0$ such that

   $$\Delta(H_m)\ \ge\ \gamma\log^2 m-1\qquad\text{for all } m\ge m_0.$$

   An additive constant or a change of logarithm base in the published bound is absorbed by decreasing $\gamma$ and increasing $m_0$. No numerical value of $\gamma$ is needed. Negative literals at depth zero in their general model play no role in the monotone submodel. This is the only external hardness input, and the report does not reprove it.
3. For comparison, take the Boolean adjacency matrix OR the identity, which represents paths of length at most one. Perform $\lceil\log(n-1)\rceil$ Boolean squarings, each using binary AND for concatenation and a balanced binary OR over the $n$ intermediate vertices, at a cost of at most $1+\lceil\log n\rceil$ levels and $O(n^3)$ gates. This gives monotone depth $O(\log^2 n)$ with $O(n^3\log n)$ binary gates. A gate-count lower bound for monotone DAGs of unrestricted size therefore cannot yield the desired depth by taking a logarithm.

## 3. Secondary result: disjoint copies with shared NOT gates

<a id="prop-1"></a>

**Proposition 1.** Let $f(0)=0$. If a circuit of depth $D$ with $s$ binary gates and $q$ NOT gates computes the OR of $k\ge2^q$ independent copies of $f$, then $f$ has a monotone circuit of depth at most $D+\lceil\log\max(1,q)\rceil$ with at most $s+\max(0,q-1)$ binary gates. A formula input gives a formula output. For an arbitrary DAG, $q$ counts gates before unfolding.

The size part of Proposition 1 is stated by Cruz [Cr]. The depth accounting and the tree remark follow directly from the same repair construction.

4. Set the excess blocks to zero. Prune gates irrelevant to the output at the start, so that every gate has depth at most $D$ from the inputs. If this changes $q$, trim the copies again. With zero NOT gates, restrict to one block. Otherwise split $2^q$ copies into equal halves, with answer $F(x)\vee F(y)$ and $F(0)=0$.
5. Following Cruz [Cr, Lemma 1 and Theorem 2], choose the first NOT gate in topological order. Its input $g(x,y)$ is monotone in the remaining bits. Replace every use of the output of this NOT, including uses inside the inputs of later NOT gates, by one parameter $z$, giving an output $B(x,y,z)$. By topological evaluation $B(x,y,\neg g(x,y))=F(x)\vee F(y)$. No monotonicity of $B$ in $z$ is assumed here.
6. If some $a$ satisfies $F(a)=0$ and $g(a,0)=1$, then $g(a,y)=1$ for all $y$. Set $x=a$ and $z=0$; this leaves $F(y)$. Otherwise $g(x,0)\le F(x)$ pointwise. Set $y=0$, $z=1$ and use $g(x,0)\vee B(x,0,1)$. Where $g=0$ this is the original output by faithful substitution. Where $g=1$ the new disjunct is 1 and $F=1$. When the removed NOT is the last one, $B$ is monotone in $z$, so on $g=1$ we have $B(x,0,1)\ge B(x,0,0)=1$, and the repair term may be omitted. [Appendix A, R1](#appendix-a) explains why a constant restriction alone need not work.
7. Keep the remaining gates, even any that become temporarily unused. Keep the current output as an OR list consisting of the restricted original output and earlier repair signals. A repair reads the input of the removed NOT, which at removal has no remaining NOT ancestor. Later original gates never read the OR list, and future block restrictions apply to every entry, so all subsequent substitutions restrict the same original wires and earlier repair terms. Each step removes one NOT and halves the copies. By induction there are at the end at most $\max(1,q)$ signals of depth at most $D$ in one disjunction. Balance it, using at most $\max(0,q-1)$ binary gates and $\lceil\log\max(1,q)\rceil$ levels, and prune unused nodes. No internal DAG is duplicated. For a formula the input subtree of a removed NOT detaches with its parent and is reused at most once in its repair, and rebalancing the disjunction preserves the tree property.
8. Alternatively, after elimination one can unfold the monotone depth-$D'$ DAG into a binary tree with at most $2^{D'}$ leaves and $2^{D'}-1$ binary gates, and then [KW, Corollary 4.2] also supplies the depth bound. Unfolding before elimination can copy the same NOT: $z=\neg a$ in $(z\wedge b)\vee(z\wedge c)$ occurs twice in the tree. A bound on binary gates does not count wires by identity either. In the stated basis each binary gate has two incoming slots and each NOT one, so there are $2s+q$ before pruning.

<a id="cor-2"></a>

**Corollary 2.** Set $p=\lfloor(n-2)/2^q\rfloor$. Whenever $p+2\ge m_0$, every circuit computing $R_n$ in the model of §1 with at most $q$ NOT gates has depth

$$D\ \ge\ \gamma\log^2(p+2)-1-\lceil\log\max(1,q)\rceil .$$

9. Use $2^q$ private sets of $p$ internal vertices with the common terminals 1 and $n$. Keep all $p(p+1)$ arcs of $H_{p+2}$ within each block and set all other bits to zero. A path cannot change blocks, since only the terminals are shared and they cannot be intermediate vertices. The restriction computes exactly the OR of $2^q$ independent copies of $H_{p+2}$. Apply steps 4–7 and then step 2. If $q\le(1-\delta)\log n$ for a fixed $0<\delta<1$, then $p\ge n^\delta(1-2/n)-1\ge n^\delta/2$ for large $n$, and the bound is $\Omega_\delta(\log^2 n)$. The largest $q$ that retains a requested $p\ge1$ in this construction is $\lfloor\log((n-2)/p)\rfloor$. To retain polynomially many vertices one needs a fixed fractional slack below $\log n$.

## 4. Secondary result: why overlapping whole copies cannot save vertices

<a id="prop-3"></a>

**Proposition 3.** Any monotone projection from $R_n$ to the OR of $k$ independent copies of $H_{p+2}$, allowing repetitions and constants on arcs, satisfies $kp\le n-2$. More generally, allow each arc of $R_n$ to be computed by an arbitrary monotone circuit of depth at most $a$ on the full tuple of inputs. For each integer $1\le h\le p$ with

$$\Delta(H_{h+2})\ >\ a+\lceil\log\lfloor n^2/4\rfloor\rceil,$$

one must have

<a id="eq-1"></a>

$$k\Bigl(p-\log\sum_{j=0}^{h-1}\binom{p}{j}\Bigr)\ \le\ n-2. \tag{1}$$

The second statement needs soundness only on tuples of maximal negative cuts, and completeness only on inputs with one positive block and all others zero. It permits sharing among the arc computations.

10. A maximal negative input of $H_{p+2}$ is obtained by choosing an internal source side $S\subseteq[p]$ and taking all available arcs except those from $\{s\}\cup S$ to its complement. Call it $Y(S)$. Adding any missing arc creates a path, since its tail is the source or adjacent to it and its head is the sink or adjacent to it. Every negative input is contained in such a cut graph, namely the one given by its reachable set. Distinct choices give distinct graphs, since the arc $s\to i$ records whether $i\in S$. So there are $2^p$ maximal negatives, and for an OR of $k$ independent copies the tuples of these cuts give $2^{kp}$ maximal negatives. Likewise $R_n$ has $2^{n-2}$ directed terminal cuts.
11. For each tuple choose a separating cut $B$ of the output graph, containing the source and excluding the sink. A monotone literal projection preserves binary joins. If two different maximal negative tuples map to graphs separated by the same $B$, their bitwise OR is also separated by $B$, because each missing crossing arc was constant zero or read a bit that is zero in both tuples. But the union of two distinct maximal negatives accepts. Hence the chosen cuts are distinct and $kp\le n-2$. This is the vertex cost in Corollary 2, and the parallel construction attains equality when $n=kp+2$. With $p=1$, $k$ independent two-arc paths already require $k+2$ vertices.
12. For general monotone preprocessing, some cut $B$ is chosen by at least $2^{kp-(n-2)}$ tuples. For each coordinate $i$ let $\mathcal S_i$ be the family of source sides in coordinate $i$ among those tuples. The class is contained in the product of these families, even if the coordinates in the class are dependent, so some $i$ has $|\mathcal S_i|\ge2^{p-(n-2)/k}$.
13. If (1) fails, that family is larger than $\sum_{j<h}\binom pj$ and therefore shatters an $h$-element set $U$: its traces on $U$ include every subset of $U$. For the counting, remove one ground element and let $A$ and $B'$ be the subfamilies with that element absent and present, with the element then erased. The total count is $|A\cup B'|+|A\cap B'|$. If the original family shatters no $h$-set, the union shatters no $h$-set and the intersection shatters no $(h-1)$-set. Induct on the ground-set size and add the two binomial sums by Pascal's rule. The bound is zero for forbidden size 0 and the full $2^p$ when $h>p$.
14. Feed an instance of $H_{h+2}$ into the positions of $U$ in copy $i$ and set every other bit to zero. Take the OR of the computed arc indicators from $B$ to its complement, at most $\lfloor n^2/4\rfloor$ indicators. Every positive input yields a terminal path by completeness, so this OR is 1. Every negative input is contained in some $Y(T)$ on $U$. Choose a tuple in the class whose $i$-th source side traces $T$ on $U$. Its bits dominate the padded negative input, so by monotonicity every output arc crossing $B$ is zero on that input. This computes $H_{h+2}$ at a depth the hypothesis forbids. The monotone preprocessors may depend on every copy; only their coordinatewise monotonicity and depth were used.
15. In particular let $p\ge n^\varepsilon$ for a fixed $\varepsilon>0$ and $a=o(\log^2 n)$. Take $h=\lfloor\sqrt p\rfloor$. Then $\log(h+2)\ge(\varepsilon/2)\log n$, and step 2 ensures the depth hypothesis for large $n$. The sum in (1) is at most $h\,p^{h-1}$, whose logarithm is $O(\sqrt p\log p)=o(p)$. Consequently $kp\le(1+o(1))(n-2)$. A sufficiently small constant multiple of $\log^2 n$ also works for $a$, for each fixed positive exponent of $p$. This rules out gaining a fixed factor by this whole type of shallow monotone embedding. It does not bound adaptive restrictions or the original circuits, and it concerns a single embedding with the stated completeness, which the construction of §8 does not provide.

**Counterchecks.** For $p=2$ the four source sides give four different terminal cuts. If two differ at $i$, one contains $s\to i$ and the other contains $i\to t$, and their union accepts. When an arc is an AND of those two variables, its output may be zero on each separately and one on the union, so step 11 must be replaced by steps 12–14, which use only one-sided containment. Allowing signed input preprocessing would invalidate step 14.

## 5. A monotone integer computed through threshold comparisons

From here on the argument uses step 2 only, independently of Propositions 1 and 3. It assumes no bound on the size of the circuit.

The plan is to force many changes from 0 to 1 at the output. On a coordinatewise increase of the input these changes increase a bounded integer. Other changes of the input need not be increases. Each such change replaces a positive instance of $H_m$ by a negative one, with distributions chosen so that no shallow monotone comparison can lose much in expectation. Independent selectors permit reusing the same vertices for many successive groups of instances.

<a id="lem-4"></a>

**Lemma 4.** Discard all gates outside the output cone of a circuit $C$ of depth $D$, retaining $q$ NOT gates. There is a nondecreasing integer function $W$ of the input with $0\le W\le2^{q+1}-1$ and $W\bmod2=C$. For every integer $t$ the test $[W\ge t]$ has binary monotone depth at most $D+q+1$. Constants, restrictions and repeated raw inputs are allowed.

16. In a fixed topological order let $b_i$ be the signal entering the $i$-th NOT gate. Let $W$ have binary digits $b_1,\dots,b_q,C$ in this order, most significant first. This fixes the range and the parity. After pruning, each input to a retained NOT has depth at most $D$; the case $q=0$ is included. No bound on the support of $b_i$ is needed. $W$ is a tool of the analysis; there is no arithmetic gate in the model.
17. For a threshold with digits $t_1,\dots,t_{q+1}$, fix the output of NOT $i$ everywhere to the constant $1-t_i$, keeping the wires that enter these NOT gates for inspection. Call the resulting $q$ input signals and the final output $u_1,\dots,u_{q+1}$. Each is a monotone function of the original inputs of depth at most $D$, and the fixed choice depends on $t$ alone. Among NOT outputs, only earlier ones can affect the input of NOT $i$. Before the first digit where $W$ and $t$ differ, all substituted NOT values agree with the actual values, so by topological order even the first differing digit is correct in $u$. If there is no difference, all digits and the output are correct. Consequently $[W\ge t]$ equals the lexicographic test $[u\ge t]$, despite arbitrary later reuse of the original NOT gates.
18. Compute this test from right to left, starting with a true comparison for the empty suffix. At position $i$ take $u_i$ OR the suffix comparison if $t_i=0$, and $u_i$ AND the suffix comparison if $t_i=1$. For threshold bit zero a one wins immediately and otherwise the suffix decides; for threshold bit one a zero loses immediately and otherwise the suffix decides. This costs at most $q+1$ more levels. Thresholds outside the range give constants. All upper level sets are increasing, so $W$ is nondecreasing. In particular, switching $C$ from 0 to 1 by increasing the input raises $W$ by at least one.
19. This is a threshold form of the ordered NOT transcript; compare the rank comparisons of Nunley [Nu], the disjunction argument of Sheshadri [Sh] and the signed decomposition described by Artsemyeu [Ar]. Indeed $C$ equals the alternating sum of $[W\ge t]$ for $t=1,\dots,2^{q+1}-1$, with odd $t$ positive, and the unsigned sum is $W=\sum_t[W\ge t]$, the identity used in step 25. Steps 16–18 supply the depth accounting directly. The tests need not share one circuit. Neither the number of unfolded NOT occurrences nor the orientation support is charged as $q$.

**Sign check.** With $C=\neg x$ there is one NOT, and $W=1$ at $x=0$ and $W=2$ at $x=1$. Taking the NOT output instead of its input as the high digit would make the integer decrease. Substituting $t_i$ instead of $1-t_i$ would invalidate step 17.

## 6. A one-sided distributional consequence of monotone depth

<a id="lem-5"></a>

**Lemma 5.** Let $h$ be a nonconstant monotone Boolean function of $b\ge1$ bits. For $0<\eta\le1$ set

<a id="eq-A"></a>

$$A(b,\eta)=3\bigl(\lceil\log_{11/8}(1/\eta)\rceil+\lceil\log_2(4(b+1))\rceil\bigr).$$

If $\Delta(h)>d+A(b,\eta)$, there are distributions $P$ on the positive inputs and $Q$ on the negative inputs of $h$ such that simultaneously for every binary monotone test $g$ of depth at most $d$,

<a id="eq-2"></a>

$$\mathbb E_P\,g-\mathbb E_Q\,g\ \le\ \eta. \tag{2}$$

The same holds on specified nonempty positive and negative sets, with $\Delta$ the least depth of a monotone separator of the two sets. In particular one may use simple paths versus maximal negative cuts for $H_m$, since a monotone separator of those classes computes $H_m$ on all inputs by containment.

20. Fix $h$, the two sets, $d$ and $\eta$. Consider the finite game whose rows are all monotone Boolean functions of depth at most $d$ on $b$ bits, a finite set regardless of circuit size, and whose columns are positive-negative pairs $(x,y)$, with entry $g(x)-g(y)$. For a mixture of columns the payoff depends only on its two marginals, so replacing a mixture by the product of its marginals $P,Q$ preserves every row payoff. Suppose (2) fails for every pair. Take the convex hull of the row vectors. If it avoided the open orthant of vectors with all coordinates $>\eta$, finite-dimensional separation would give a nonzero linear functional whose supremum on the hull is at most its infimum on the orthant. Each coefficient must then be nonnegative, or the infimum would be $-\infty$. Normalizing to sum one gives a column law with payoff at most $\eta$ on every row, contrary to the assumption. So some mixture of rows has expected difference $>\eta$ simultaneously on every pair.
21. Let $a$ be the minimum expected test value over positives and $b'$ the maximum over negatives for this mixture, so $a-b'>\eta$. With probability $1/2$ use a sampled test, and otherwise a constant bit with mean $1-(a+b')/2$, which lies in $[0,1]$. The acceptance probability is at least $1/2+\eta/4$ at each positive input and at most $1/2-\eta/4$ at each negative input. These random choices form a distribution over circuits, each of depth at most $d$.
22. Combine three independent samples at a time by ternary majority, computed as the OR of three binary pairwise ANDs at a cost of three levels. At a fixed input, if the success probability is $1/2+z$, the new bias is $z(3/2-2z^2)$. While $z\le1/4$ this is at least $(11/8)z$, and a larger bias never decreases. Starting from $\eta/4$, the first ceiling in $A$ suffices to reach error $e\le1/4$. Thereafter one round gives $3e_{\text{new}}\le(3e)^2$. After $r=\lceil\log_2(4(b+1))\rceil$ further rounds, $3e\le(3/4)^{2^r}\le((3/4)^4)^{b+1}<2^{-(b+1)}$, since $(3/4)^4<1/2$. For $\eta=1$, (2) holds trivially.
23. All inputs see the same random circuit; independence across inputs is not needed. A union bound over at most $2^b$ inputs gives one fixed monotone circuit of depth at most $d+A$ that is correct on every required input. This contradicts the hypothesis and proves (2). The one-sided sign is essential: dense negative cuts may have far higher acceptance than sparse paths for some $g$. No average-case hypothesis on reachability and no randomness in $C$ is assumed.

## 7. Charging changes of independent blocks

<a id="lem-6"></a>

**Lemma 6.** Let a Boolean function on a tuple of blocks of $b$ bits each be computed by substituting constants and positive variables, possibly repeated, into the circuit $C$ of Lemma 4. Consider a sequence that begins with all blocks zero, involves $J$ distinct blocks, and in a fixed order changes each block once from zero to an arbitrary positive instance of $h$ and later once from that instance to an arbitrary negative instance of $h$. Suppose that $K$ of the zero-to-positive changes always switch the answer from 0 to 1, whatever the choices within these classes. If $\Delta(h)>D+q+1+A(b,\eta)$, then, writing $M=2^{q+1}-1$,

<a id="eq-3"></a>

$$K\ \le\ M(1+J\eta). \tag{3}$$

24. Use $d=D+q+1$ in Lemma 5 and obtain a single pair $P,Q$ valid for every row of depth at most $d$ before any sampling. Sample positive settings independently from $P$ and negative settings independently from $Q$, independently across blocks. These choices determine an input at every stage. A zero-to-positive change increases the projected input weakly, including repeated bits. So each of the $K$ designated changes increases $W$ by at least one for every sample, by step 18, and the other zero-to-positive changes never decrease it.
25. At a positive-to-negative change of block $j$, condition on the settings of all other blocks. The order and the block identities are fixed independently of the samples, so block $j$ still has law $P$ before and $Q$ after. For each $t$, $[W\ge t]$ as a function of block $j$ is a monotone test of depth at most $d$ by steps 17–18, since constants and repeated positive variables cost no levels. Inequality (2) bounds the drop in its expectation by $\eta$. Summing over $t=1,\dots,M$ and using $W=\sum_t[W\ge t]$ bounds the conditional, and hence the unconditional, expected drop of $W$ by $M\eta$. This is not a pointwise monotonicity claim. Choosing the context based on the history of block $j$ could fail; [Appendix A](#appendix-a) records a finite example where it gives a drop of $22/9>M\eta=7/6$. The schedule in §8 makes no such choice.
26. Telescoping expectations gives $K-JM\eta\le\mathbb E\,W_{\text{end}}-\mathbb E\,W_{\text{start}}\le M$. No independence between successive values of $W$ is needed. This proves (3), with a loss charged for every reset, including selector resets. One cannot pick a different worst-case negative depending on an observed positive and then reuse (2) conditionally on the history.

**Scale.** The count $J$ will be at most polynomial in $n$, and one can take $\eta=n^{-4}$. The amplification cost in Lemma 5 is then $O(\log n)$. This uses the logarithmic depth of amplification in step 22; an overhead of order $\log^2 n$ at this point would not suffice.

## 8. Vertex reuse with no bypass in an active round

<a id="lem-7"></a>

**Lemma 7.** For integers $m\ge3$, $d_0\ge2$ and $B\ge1$ there is a projection by positive variables and constants into directed reachability on

<a id="eq-4"></a>

$$n_\star=2+(m+1)m(2mB)^{d_0}+2m|V| \tag{4}$$

vertices that admits the sequence of Lemma 6 with $h=H_m$, $K$ data blocks and $J=K+2|V|$ blocks in all, where $V$ is a direction set with

<a id="eq-5"></a>

$$\frac{B^{d_0-2}}{d_0}\le|V|\le B^{d_0},\qquad K\ \ge\ \frac{m^{d_0-1}B^{2d_0-4}}{d_0^2}. \tag{5}$$

Here $d_0$ is a fixed geometric dimension, unrelated to the test depth $d$ of Lemma 5. Write $[r]=\{1,\dots,r\}$. The construction uses the unique-path collections and layered-product idea of Assadi, Konrad, Naidu and Sundaresan [AKNS]; we give the counts for polynomial length and the full no-bypass argument.

27. In $[B]^{d_0}$ take a largest set $V$ of integer vectors with one common squared norm $R$. Positive squared norms lie in $[1,d_0B^2]$, giving the first inequality in (5). For each $v\in V$ take a largest set $A_v$ of points $a\in[mB]^{d_0}$ with one fixed scalar product $a\cdot v=c_v$. Scalar products lie in $[1,d_0mB^2]$, so
   <a id="eq-Av"></a>

   $$|A_v|\ \ge\ \frac{(mB)^{d_0}}{d_0mB^2}=\frac{m^{d_0-1}B^{d_0-2}}{d_0}.$$

   Set $K=\sum_v|A_v|$; multiplying gives (5). For $u,v\in V$, $v\cdot u=R-\|v-u\|^2/2\le R$, with equality only for $u=v$.
28. Make $m+1$ layers indexed $\ell=0,\dots,m$. Each contains all vertices $(\ell,z,i)$ with $z\in[2mB]^{d_0}$ and $i\in[m]$. For every pair $(v,a)$ with $a\in A_v$ supply one independent block $X_{v,a}$ of $H_m$. Its positions on the layers are $a+\ell v$, all inside the grid. For $\ell<m$ put arcs
   <a id="eq-arc"></a>

   $$(\ell,\ a+\ell v,\ i)\ \to\ (\ell+1,\ a+(\ell+1)v,\ j).$$

   Use the constant 1 for $i=j$ (a wait), the variable $X_{v,a}(i,j)$ for each available arc of $H_m$, and leave other arcs absent. Each block keeps all $(m-2)(m-1)$ free variables. An interlayer arc determines $v$ by subtraction, then $a$ by subtracting $\ell v$ from its tail position, then the two states. Thus even at shared vertices there are no conflicting arc assignments: distinct directions may share positions without sharing a labelled arc. The same bit is repeated at all $m$ transitions, which a projection allows.
29. Add two global terminals $s,t$. For each $v$ add private disjoint $m$-vertex copies of $H_m$, labelled $I_v$ and $O_v$, with independent inputs. Add constant arcs from $s$ to the source of $I_v$, and from its sink to each $(0,a,1)$ with $a\in A_v$. Add constant arcs from each $(m,a+mv,m)$ with $a\in A_v$ to the source of $O_v$, and from its sink to $t$. All unlisted arcs are absent. These are the only ways into and out of the layers. The selectors cost $2m|V|$ vertices. Their evaluation is part of graph reachability; the projection spends no gates computing a selector.
30. Suppose $I_v$ and $O_v$ accept and all selectors of other directions reject. Any terminal path then makes exactly $m$ interlayer steps, starting at a position $a$ and ending at $a'+mv$ with $a,a'\in A_v$. The scalar product with $v$ increases by $mR$, since $a\cdot v=a'\cdot v$. Each step contributes at most $R$ by step 27, so the sum of the $m$ nonnegative deficits vanishes and every displacement is $v$; then $a=a'$. The unique start determined by every successive arc in step 28 is $a$. So no bit of any other block can provide a bypass, even if all other data directions are filled with ones. For fixed $v$, distinct $a$ occupy disjoint positions on each layer.
31. Along that sequence of positions the states start at 1 and end at $m$. The allowed state transitions are exactly the arcs of $X_{v,a}$ and waits, so a terminal path implies $H_m(X_{v,a})=1$. Conversely a simple accepting path in $X_{v,a}$ has length at most $m-1$ and extends by waits to $m$ steps, giving a terminal path. Consequently, when only $v$ is selected, the answer is exactly the OR of its $|A_v|$ blocks. If all entry selectors reject, or all exit selectors reject, the answer is zero.
32. Start with every block zero. In a fixed order of directions $v$, change $I_v$ and $O_v$ from zero to positive instances of $H_m$, then run through the data blocks of $v$ in a fixed order; for each, change it from zero to a positive instance and then to a negative instance before processing the next. At each data activation all earlier data blocks of the same direction reject and later ones are zero, so steps 30–31 give a switch from 0 to 1. After all data blocks of $v$, change $I_v$ and $O_v$ separately to negative instances before opening another direction. Older negative blocks stay in place, with their ones. Each block gets exactly one change of each kind, there are $J=K+2|V|$ blocks and $2J$ moves, and every selector reset is charged in step 26. This verifies the hypotheses of Lemma 6 for $K$ data activations. No claim about an OR across simultaneously active directions is used.
33. Distinct blocks have disjoint nonempty sets of variable arcs, so $J\le n_\star^2$. The layers have $(m+1)m(2mB)^{d_0}$ vertices; adding the selectors and the global terminals gives (4). Relabel $s,t$ as $1,n$ and pad to any $n\ge n_\star$ with isolated vertices, setting all loops and unused arcs to zero. Relabelling and padding preserve the exact Boolean projection.

**Hand check.** For $v=(1,2)$ and $u=(2,1)$ both squared norms are 5. A step $u$ advances the scalar product with $v$ by 4, so even one such step makes the required net increase $5m$ impossible when both endpoints are indexed by the same slice $A_v$. The two directions can still occupy the same position, since $(3,4)+u=(4,3)+v$. Different active entry and exit directions would allow splicing there, so the private selectors and their order are needed ([Appendix A, R6](#appendix-a)).

## 9. Parameters and conclusion

34. <a id="eq-params"></a>Fix an integer $k\ge3$ and set $d_0=k$, $B=m^k$. From (4)–(5), using $|V|\le B^k$, for all $m\ge3$

    $$n_\star\le C_k\,m^{\alpha},\quad C_k=2^{k+1}+4,\quad \alpha=k^2+k+2;\qquad K\ge m^{\beta}/k^2,\quad \beta=2k^2-3k-1.$$

    Indeed the grid term is at most $2^{k+1}m^{k^2+k+2}$, and $2+2m|V|\le4m^{k^2+k+2}$. The exponent of $K$ is $k-1+k(2k-4)$. Thus $2\alpha-\beta=5k+5$ and $\beta/\alpha=2-(5k+5)/(k^2+k+2)$, which tends to 2. For $k=6$ this gives $\alpha=44$, $\beta=53$, $n_\star\le132\,m^{44}$ and $K\ge m^{53}/36$. Since $53/44-11/10=23/220>0$, $k=6$ suffices for $\rho=11/10$.
35. For a fixed $\rho\in(0,2)$ choose $k\ge3$ once with $\beta/\alpha>\rho$. Write $L=\log n$ and $x=(n/C_k)^{1/\alpha}$, and put $m=\lfloor x\rfloor$. For $x\ge2$, $x/2\le m\le x$. Hence $n_\star\le n$, and $K\ge c_k n^{\beta/\alpha}$ with $c_k=2^{-\beta}C_k^{-\beta/\alpha}/k^2$. Moreover $\log m\ge L/(2\alpha)$ once $L\ge2(\log C_k+\alpha)$. Increase $n$ further so that $m\ge\max(3,m_0)$. These bounds hold for every sufficiently large integer $n$, with no perfect-power assumption. The block length $b=(m-2)(m-1)$ is at most $n^2$.
36. <a id="eq-final"></a>Suppose $q\le\lfloor\rho\log n\rfloor$ and $D<\gamma L^2/(8\alpha^2)$, with $\gamma$ from step 2. Take $\eta=n^{-4}$. Since $(11/8)^3>2$ and $b\le n^2$, the two ceilings in $A(b,\eta)$ are at most $12L+1$ and $2L+4$, so $q+1+A+1\le44L+17$. For fixed $k$, take $n$ large enough that $44L+17<\gamma L^2/(8\alpha^2)$. Then $D+q+1+A<\gamma L^2/(4\alpha^2)-1\le\Delta(H_m)$. Hence Lemmas 4–7 apply and give

    $$c_k\,n^{\beta/\alpha}\ \le\ K\ \le\ (2^{q+1}-1)(1+Jn^{-4})\ \le\ 2n^{\rho}(1+n^{-2}).$$

    This fails as soon as $c_k n^{\beta/\alpha-\rho}>4$, which holds for all sufficiently large $n$ since $\beta/\alpha>\rho$. Thus $c_\rho=\gamma/(8\alpha^2)$ suffices, independently of the circuit and of $n$; for $\rho=11/10$ and $k=6$ this is $\gamma/(8\cdot44^2)$. The argument has no size restriction. All randomness occurs in the analysis of a fixed exact circuit.
37. <a id="step-37"></a>The constants depend on the fixed gap $2-\rho$. For every fixed $k$ the exponent ratio $\beta/\alpha$ is strictly below 2, so the comparison cannot be continued to $\rho=2$. More directly, at $q=\lfloor2\log n\rfloor$ we have $M=2^{q+1}-1\ge n^2$, because $n^2$ is an integer; since $K\le J\le n^2$, inequality (3) is then vacuous. This is a limitation of the proof, and no counterexample at the endpoint follows. Section 4 imposes no contradictory upper bound on this $K$: with all selectors off, even one positive data block fails to make the graph accept, so the completeness hypothesis of Proposition 3 fails. The only OR required in §8 is within one selected direction. Using a sequence of special inputs is legitimate because the given circuit is exact on every graph produced by the projection.

**Dependencies.** Step 2 uses the external monotone connectivity bound; step 3 is an elementary comparison. Steps 4–9 adapt the two-block reduction of Cruz, and steps 10–15 independently bound fixed-copy preprocessing. Steps 16–19 use the topological NOT digits. Steps 20–23 use finite minimax, with the separating-hyperplane argument in step 20, and independent majority amplification. Step 24 depends on both. Step 25 uses the one-sided sign of (2) for the upper level sets, and step 26 sums those losses. Steps 27–33 construct the sequence for step 26. Steps 34–36 use only step 2 and steps 16–33; this chain is the proof of Theorem A.

## 10. Limits of the method

**The endpoint.** An independent review observed that a lower bound at the endpoint would have strong consequences. For $n$ a power of two, $n\ge4$, only $(n-2)(n-1)+1$ input bits matter by step 1. Beals, Nishino and Tanaka [BNT] invert $N'$ bits simultaneously with $\lceil\log(N'+1)\rceil$ NOT gates at depth $O(\log N')$. Here $N'=(n-2)(n-1)+1$ requires at most $2\log n$ NOT gates. From any depth-$D$ circuit with unrestricted negations one can compute both polarities of every gate by dual AND/OR operations in parallel, swapping the two wires at each NOT; with the initial inverter this uses depth $D+O(\log n)$. For general $n$, restrict to the largest power of two at most $n$, keeping both terminals, which loses at most one in $\log n$. Consequently a depth lower bound of order $\log^2 n$ with $\lfloor2\log n\rfloor$ NOT gates would imply a depth lower bound of order $\log^2 n$ for circuits with no restriction on negations. The review's accounting of Kardeş [Ka] extends this to the budget $\lfloor2\log n\rfloor-c$ for every fixed integer $c\ge0$ (see [PRIORART.md](../PRIORART.md#endpoint)). Theorem A, with a saving proportional to $\log n$, gives no such consequence.

**Disjunction transfer.** To obtain $\Omega_\delta(\log^2 n)$ from Corollary 2 one needs $q\le(1-\delta)\log n$ for fixed $0<\delta<1$. By Proposition 3, a single embedding of independent $H_{p+2}$ copies with the stated soundness and completeness cannot save a fixed factor in vertices when $p\ge n^\varepsilon$ for fixed $\varepsilon>0$ and monotone arc preprocessing has depth $o(\log^2 n)$, so the direct disjunction transfer stops at a fixed fractional slack below $\log n$. Theorem A avoids this by not requiring the graph to compute an OR of all its blocks at once (step 37).

**Average case.** Lemma 5 is a distributional statement about monotone tests, derived from a worst-case depth bound. Theorem A concerns exact computation on all inputs. The report proves no average-case lower bound for circuits with few negations.

## 11. Related work

[PRIORART.md](../PRIORART.md) gives statements, identifiers and the exact overlap for each source below.

**The imported bound.** Karchmer and Wigderson [KW] prove monotone depth $\Omega(\log^2 m)$ and monotone formula size $m^{\Omega(\log m)}$ for undirected $s$–$t$ connectivity, through the monotone communication characterization. Raz and Wigderson [RW] show that for this function, depth at most $\alpha\log n\log\ell$ forces $\Omega((n/\ell)^2)$ distinct negated input variables in a model where negations appear only at inputs. In the present model one internal NOT applied to an OR of many bits exposes all of them negatively after De Morgan expansion, so that count is a different resource.

**Inversion complexity.** Markov [Ma], in the form stated by Jukna [Ju], determines the number of NOT gates needed by a system of functions from the maximum, over increasing chains, of the number of steps at which some output decreases. Fischer [Fi1, Fi2] shows that $\lceil\log(N+1)\rceil$ NOT gates suffice to simulate any circuit on $N$ inputs with polynomial overhead, and Beals, Nishino and Tanaka [BNT] invert $N$ bits with that many NOT gates in $O(N\log N)$ gates and depth $O(\log N)$. The simultaneous inverter gives the endpoint comparison in §10. Kardeş [Ka] uses a seed recursion and a first-NOT disagreement to obtain an explicit monotone family in P needing at least $\log N-(4+\varepsilon)\log\log N$ NOT gates for polynomial size.

**Disjoint copies.** Jukna [Ju] fixes a first NOT on disjoint copies with separate outputs. Cruz [Cr] treats a single output: the ECCC report TR26-361 states the size part of Proposition 1 for the OR of at least $2^q$ disjoint copies with $f(0)=0$, at cost $s+\max(q-1,0)$ binary gates. Our depth and tree accounting follow from the same repair. Guo and Komargodski [GK] convert formulas with $t$ NOT occurrences into circuits with $\log t+O(1)$ NOT gates; unfolding a DAG can multiply $t$ without preserving the count of distinct NOT gates.

**Boundary covers.** Amano and Maruoka [AM] prove a superpolynomial size bound for a clique function with at most $\lfloor(\log\log n)/6\rfloor$ NOT gates, using a cover of the edge boundary; Andrades [An, Theorem 2.1, §3, Theorem 1.1] restates the cover and combines one-sided expectation differences with telescoping and obtains a superpolynomial size lower bound for half-clique with at most $(1/2)\log n-\log\log n-\omega(1)$ NOT gates. An independent review observed that the boundary cover gives a shorter form of our charge. For each NOT input $i$ take its signal under each of the $2^{i-1}$ settings of earlier NOT outputs, and take the output $C$ under each of the $2^q$ full settings. These $M=2^{q+1}-1$ signals are monotone of depth at most $D$. If $x\le y$ and $C(x)\ne C(y)$, the first differing NOT input under the common preceding setting, or the output under the common full setting, rises and no signal falls, so their sum gains at least one. Step 25 applies term by term to this sum and proves (3) already under $\Delta(h)>D+A(b,\eta)$, without the $q+1$ levels of Lemma 4. This is a close precedent for steps 16–26; it supplies no reachability schedule.

**Transcripts and distributions.** Rossman [Ro] transfers an advantage bound $\delta$ against monotone circuits for a balanced monotone function under a law satisfying the FKG lattice condition to advantage at most $(2^{q+1}-1)\delta$ with $q$ negations at the same size and depth, and obtains an explicit function in monotone $\mathsf{SAC}^1$ that is hard on average under the uniform distribution for $\mathsf{NC}^1$ circuits with $(1/2-\varepsilon)\log N$ negations. Our hypothesis is a worst-case depth bound; the laws $P,Q$ of Lemma 5 need not satisfy the FKG condition, and the result is a worst-case lower bound. Sheshadri [Sh, §10, Theorem 17] orders the NOT inputs and charges successive changes on an OR of disjoint copies for a size bound, with the preceding negative prefix as baseline. Nunley [Nu, §11] gives the odd comparisons $[2r+C\ge2i+1]$ by freezing branches with a backward AND/OR recursion, and Artsemyeu [Ar] describes, in the author abstract, a pointwise signed sum of $2^q$ positive and $2^q-1$ negative monotone tests; these counts agree with step 19. Our reachability graph computes an OR only while the corresponding selectors are active, which is why step 25 charges each reset separately instead of using a common baseline. The amplification in steps 21–23 is of the type used for Valiant's monotone formula for majority [Va].

**Geometric collections.** Assadi, Konrad, Naidu and Sundaresan [AKNS, Definitions 4.3–4.6, Lemma 4.7] introduce collections of paths that exclude mixed paths between a group's starts and ends, for a semi-streaming lower bound for maximal independent set. Their stated Proposition 4.5 uses lengths at most $2^{(\log n)^{1/4}}$, but an independent review found that their construction admits the parameters needed here directly: grouping lines by an extrapolated origin instead of by direction and scalar product gives at least $m^{60}/6$ activations for $k=6$ under the same bound $132\,m^{44}$ on vertices, compared with $m^{53}/36$ in step 34. Either suffices. Polynomial length therefore needs no new geometric principle. The source does not state a circuit lower bound or the schedule with separately charged selectors.

## 12. Finite checks

The folder [checks/](../checks/README.md) contains seven programs that test finite instances of the steps, and ten negative controls, each a deliberately corrupted claim that must fail with a specific assertion. They cover the counting of shared versus distributed NOT gates and route R1, the elimination of two shared NOT gates (steps 5–7), the ordered threshold comparisons on all monotone tables for two raw bits and two NOTs or one raw bit and three NOTs (steps 16–18), a tight finite one-sided game and a two-NOT circuit showing why the context must not depend on a block's history (steps 20–25), the layered construction with two and six directions (steps 27–32), the cut and shattering counts (steps 10–13) and the arithmetic of steps 22 and 34. The checks use exact arithmetic and the Python standard library. They do not certify the asymptotic statements, the imported theorem or the minimax argument.

## 13. Status

One independent blind AI referee report (paper review and finite checks) gave the verdict HOLDS. It supported all 37 steps without repair, conditional on the Karchmer–Wigderson theorem [KW]. The referee checked the import against the STOC author text and journal abstract. No human referee has reviewed the proof. Nothing is formalized in Lean, and the report contains no machine-checked proof. The search found no equivalent statement, but coverage and full-text access were incomplete. Novelty is unknown. The report makes no priority, record or first claims.

## 14. AI use

The proof and its finite checks were drafted by an AI research agent (OpenAI GPT-6.3 Astra) working under the author's direction. A separate Astra instance refereed the proof blind, without access to the drafting agent's notes. It also checked prior work and checked the imported Karchmer-Wigderson bound against its source. This report was written by Claude Opus 5.5 (Anthropic) from the reviewed proof. A further Astra instance compared it line by line with the reviewed proof and the referee report, and its corrections are applied in this release. Claude Opus (Anthropic) coordinated the agents, assembled the release files and reran the reproduction checks. No human referee has reviewed the proof. The author chose the problem, set the review and release requirements, and is responsible for the content.

## Appendix A. Routes that fail

<a id="appendix-a"></a>

These examples were recorded while developing and reviewing the proof. Each shows why a step is stated as it is. Several are executed by the [finite checks](../checks/README.md).

- **R1. Fixing a NOT by sacrificing a parallel copy.** Let the answer be $ab\vee cd$ for the two paths $1\to2\to4$ and $1\to3\to4$. To keep $ab$ decisive with $a,b$ free one must rule out $cd=11$; then the threshold-two test on $a,b,c,d$ is false at $a=b=0$ and true at $a=b=1$, so its negation is not fixed. A single shared NOT of $a\vee b$ becomes two NOT gates after pushing it to the inputs by De Morgan, so reuse of a complemented signal cannot justify the smaller count. Hence step 6 uses a repair term instead of a constant restriction.
- **R2. Sharing vertices among plus-only copies.** A shared internal vertex can splice a prefix of one copy to a suffix of another. The cut injection of step 11 does not extend to an AND preprocessor, since for $g(x,y)=x\wedge y$ the inputs 10 and 01 have an accepting union; steps 12–14 handle this case.
- **R3. Balanced first NOT with later reuse.** For three disjoint two-arc paths take $g=[\text{weight}\ge3]$, $u=\neg g$ and $v=\neg((u\wedge x_1)\vee(u\wedge x_5))$. The circuit $(H\wedge u)\vee(H\wedge v)$ computes the OR $H$ of the three paths, since $u=0$ forces $v=1$. Fixing one whole path leaves $g$ taking both values, so no constant forcing retains two free paths.
- **R4. Sending the disagreements.** For $H_4$ with arcs ordered 12, 13, 23, 24, 32, 34, take $X=100100$ and $Y=100011$, $g$ the threshold three on the six bits, $u=\neg g$, $v=\neg(u\wedge x_{12})$ and $C=(H_4\wedge u)\vee(H_4\wedge v)=H_4$. The input-digit integers are 3 and 4. A descent on the reversed comparison can return arc 32, present only in $Y$, whereas the monotone search relation for this pair asks for an arc of $X$ absent from $Y$, such as 24. This led to summing comparisons over a distribution instead.
- **R5. Two-sided or pointwise replacement.** A test counting arcs is larger on a dense cut than on a sparse path, while the test reading arc 24 has the opposite sign. For the laws below, the simultaneous estimate is one-sided. In the finite game of the checks, the depth-one value is exactly $1/6$ while the test $ae$ on arcs 12 and 32 has difference $-1/2$, so a two-sided bound fails.
- **Context chosen from the history.** In a two-block example with a shared NOT ([checks](../checks/README.md), `game.py`), copying the positive sample of block $Y$ into block $X$ keeps both marginal laws but raises the expected drop at the reset of $X$ to $22/9>M\eta=7/6$. The product law of step 24 gives $4/9$.
- **R6. Reusing positions without both protections.** With $m=3$, $u=(2,1)$, $v=(1,2)$ and scalar product 7, the starts $(2,3)$ for $u$ and $(3,2)$ for $v$ meet at $(4,4)$ on layer 1. Put only $1\to2$ in that $u$ block and only $2\to3$ in that $v$ block, leaving the rest empty. All data blocks reject, yet an entry of direction $u$ and an exit of direction $v$ permit the state walk 1, 2, 2, 3. Admitting the off-slice start $(2,3)$ for $v$ creates the same bypass. If the directions do not share one squared norm, a path can also change direction: with $u=(1,3)$, $v=(2,2)$, $w=(3,1)$ and only $v$ selected, negative blocks still yield an accepting path. Step 27 requires a common norm for this reason.
- **R7. Applying an independent-disjunction theorem verbatim.** The graph of §8 does not compute the OR of all its data blocks; with all selectors off every path is cut. A single baseline before a data change need not lie below the settings at the end of a selector's lifetime, so step 25 pays separately for each selector change.
- **R8. Removing a NOT without the repair.** For four path answers let $L=p_1\vee p_2$, $R=p_3\vee p_4$ and $C=\neg\neg L\vee R$. Setting $R=0$ and replacing the first NOT by 1 returns 0 at $p_2=1,p_1=0$. Reattaching $L$ by an OR corrects the function.

## References

- [AKNS] Assadi, Konrad, Naidu and Sundaresan. arXiv:2312.13178v1. Definitions 4.3–4.6, Lemma 4.7, Claim 4.8, §4.3. https://arxiv.org/pdf/2312.13178#page=18
- [AM] Amano and Maruoka. SIAM J. Comput. 35 (2005). https://doi.org/10.1137/S0097539701396959
- [An] Andrades. arXiv:2611.41792v1, Theorem 1.1, Theorem 2.1, §3. https://arxiv.org/pdf/2611.41792#page=3
- [Ar] Artsemyeu. Hexagon preprint 2612.06086v1, author abstract. https://hexagonmath.org/users/user_e78f3835-05a9-420b-96cf-e411bd586b3e
- [BNT] Beals, Nishino and Tanaka. SIAM J. Comput. 27 (1998). https://doi.org/10.1137/S0097539794275136
- [Cr] Cruz. *A single-output reduction for circuits with few negations.* ECCC TR26-361. https://eccc.weizmann.ac.il/report/2026/361/
- [Fi1] Fischer. MIT/LCS/TM-65, Theorems 14 and 16. https://publications.csail.mit.edu/lcs/pubs/pdf/MIT-LCS-TM-065.pdf
- [Fi2] Fischer. Frankfurt lectures, Theorems 4.3–4.5. https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=20
- [GK] Guo and Komargodski. RANDOM 2015. https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.850
- [Ju] Jukna. Information Processing Letters 89 (2004). Theorem 1.1, Lemma 2.2, Theorem 2.1. https://web.vu.lt/mif/s.jukna/ftp/last.pdf#page=3
- [Ka] Kardeş. arXiv:2612.00464v1, Lemma 2.1, Theorem 2.3, Lemma 5.1, Theorem 5.2. https://arxiv.org/pdf/2612.00464#page=4
- [KW] Karchmer and Wigderson. STOC 1988, §4, p. 545, Corollaries 4.1 and 4.2. SIAM J. Discrete Math. 3 (1990) 255–265. https://doi.org/10.1137/0403021
- [Ma] Markov. J. ACM 5 (1958) 331–334. https://doi.org/10.1145/320941.320945
- [Nu] Nunley. Hexagon preprint 2612.04373v1, §11 and §14. https://hexagonmath.org/pdf/2612.04373v1#page=18
- [Ro] Rossman. CCC 2015, Lemma 1.3 and Corollary 1.4. https://doi.org/10.4230/LIPIcs.CCC.2015.392
- [RW] Raz and Wigderson. *Probabilistic communication complexity of Boolean relations.* Theorem 4.1 and Corollary 4.1. https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/RW89/RW89.pdf#page=25
- [Sh] Sheshadri. arXiv:2608.07611v2, §10, Theorem 17. https://arxiv.org/pdf/2608.07611v2#page=30
- [Va] Valiant. https://doi.org/10.1016/0196-6774(84)90016-6
