# Quadratic-logarithmic depth for directed reachability with at most $\rho\log_2 n$ negations for fixed $0<\rho<2$

[Preliminary report, version 0.1.0](report/report.pdf) · [LaTeX source](report/report.tex) · [Markdown proof](proofs/PROOF.md) · [Display crosswalk](proofs/CROSSWALK.md) · [Prior work](PRIORART.md)

**Model.** This is a negation-limited model. Each circuit is a finite DAG with one output. Circuits use binary AND, binary OR and unary NOT gates, with unbounded fan-out, arbitrary sharing and no bound on size. Every NOT gate counts once, including NOT gates applied directly to inputs. No complemented input or wire is free. Raw inputs and constants have depth zero. Depth is the largest number of gates on an input-output path. The circuit must be correct on every input.

**Theorem A.** For every fixed $0<\rho<2$ there is $c_\rho>0$ such that for all sufficiently large $n$, every such circuit that computes exact directed reachability from vertex 1 to vertex $n$ on all $n^2$ adjacency bits including loops, with at most $\lfloor\rho\log_2 n\rfloor$ distinct NOT gates, has depth at least $c_\rho(\log_2 n)^2$.

For $\rho=11/10$ one can take $k=6$ and $c_\rho=\gamma/(8\cdot44^2)$. Here $\gamma>0$ is an absolute constant from the monotone depth lower bound of [Karchmer and Wigderson](https://doi.org/10.1137/0403021) (SIAM J. Discrete Math. 3 (1990) 255–265) for undirected $s$–$t$ connectivity, in the form $\Delta(H_m)\ge\gamma\log_2^2 m-1$ for all large $m$ ([step 2](proofs/PROOF.md#eq-import)). That theorem is the only external hardness input, and the report uses it without reproof.

## Limits

- The method gives nothing at $\rho=2$: with $\lfloor2\log_2 n\rfloor$ NOT gates the counting inequality is vacuous ([step 37](proofs/PROOF.md#step-37)).
- A depth bound of order $\log^2 n$ at that endpoint would imply the same bound for circuits with no restriction on negations, since for powers of two $n\ge4$ the relevant bits can be inverted in logarithmic depth with at most $2\log_2 n$ NOT gates. For general $n$, restrict to the largest power of two at most $n$, keeping both terminals ([endpoint deduction](PRIORART.md#endpoint)). The result therefore entails no lower bound for unrestricted circuits and no separation of complexity classes.
- Theorem A is a worst-case statement about exact computation. The one-sided distributional inequality ([Lemma 5](proofs/PROOF.md#lem-5)) is a step in the proof, not an average-case lower bound for the circuit.

**Secondary results.** [Proposition 1](proofs/PROOF.md#prop-1) and [Corollary 2](proofs/PROOF.md#cor-2) transfer monotone hardness through an OR of disjoint copies and give depth $\Omega_\delta(\log^2 n)$ for $q\le(1-\delta)\log_2 n$ and fixed $0<\delta<1$. [Proposition 3](proofs/PROOF.md#prop-3) shows that this direct disjunction transfer via the embeddings of step 15 stops at a fixed fractional slack below $\log_2 n$, a limitation of that method.

## Argument

Order the NOT gates topologically. The inputs to the NOT gates and the output form a bounded integer that is nondecreasing under coordinatewise input increases, and each threshold of this integer is a shallow monotone function ([Lemma 4](proofs/PROOF.md#lem-4)). A worst-case monotone depth bound yields distributions $P,Q$ on positive and negative instances, respectively, under which each shallow monotone test $g$ satisfies $\mathbb E_P g-\mathbb E_Q g\le\eta$ ([Lemma 5](proofs/PROOF.md#lem-5)). A reachability graph reuses its vertices for polynomially many independent instances, guarded by private selectors, so that each designated data activation forces the output from 0 to 1 while each reset, including a selector reset, costs little in expectation ([Lemmas 6 and 7](proofs/PROOF.md#lem-6)). Counting activations against the range of the integer gives the bound for every fixed $0<\rho<2$ ([step 36](proofs/PROOF.md#eq-final)).

## Prior work

The [comparison](PRIORART.md) describes what is taken from prior work and what the proof adds. Cruz ([ECCC TR26-361](https://eccc.weizmann.ac.il/report/2026/361/)) already states the size part of Proposition 1. The boundary-cover method of Amano and Maruoka, restated by Andrades, gives a [shorter form of the charge](PRIORART.md#boundary-cover). Sheshadri (arXiv:2608.07611) gives an ordered transcript charge for size. The vertex reuse uses the geometric collections of [Assadi, Konrad, Naidu and Sundaresan](PRIORART.md#geometry). The proof adds the combination for depth. The report makes no priority, record or first claims.

## Reproduction

Run the [finite checks](checks/README.md) from the repository root with a POSIX shell and Python 3.9 or newer.

~~~sh
./checks/run_all.sh
~~~

The runner uses only the Python standard library and takes a few seconds. It runs seven programs and ten negative controls and compares their output with [the expected transcript](checks/expected.txt). Set `PYTHON` to choose an interpreter. These finite examples test specific steps and specific errors. They cannot establish the asymptotic theorem.

Rebuild the PDF with pdfLaTeX and latexmk from a full TeX Live installation. The references are part of the source. The output is `report/build/report.pdf`.

~~~sh
cd report
latexmk -norc -pdf -interaction=nonstopmode -halt-on-error -file-line-error -no-shell-escape -outdir=build report.tex
~~~

## Status

One independent blind AI referee report (paper review and finite checks) gave the verdict HOLDS. It supported all 37 steps without repair, conditional on the Karchmer–Wigderson theorem. The referee checked the import against the STOC author text and journal abstract. No human referee has reviewed the proof. Nothing is formalized in Lean, and the report contains no machine-checked proof. The search found no equivalent statement, but coverage and full-text access were incomplete. Novelty is unknown.

The section "Use of AI tools" at the end of the report gives the AI-use statement.

## Citation and licenses

See [CITATION.cff](CITATION.cff), [Zenodo metadata](.zenodo.json) and [licensing](LICENSING.md). The text uses CC BY 4.0. The checks use Apache-2.0.
