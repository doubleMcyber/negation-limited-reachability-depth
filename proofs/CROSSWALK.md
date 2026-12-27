# Display crosswalk

This file maps every displayed statement of the [PDF](../report/report.pdf) and the [Markdown proof](PROOF.md) to its source in the reviewed proof and to the step of the independent referee report that supports it. Steps 1 to 37 in this release keep the numbering of the reviewed proof, so each step $k$ here corresponds to step $k$ there. No mathematical repair was requested or made. The first two tables identify the clarifications to the numbered argument. The last table covers the surrounding text.

## Source key

The identifiers below distinguish the reviewed texts from the files in this release. No review file is needed to read the proof.

- P denotes the reviewed proof `PROOF.md`, 150 lines, SHA-256 `ee8de5d0d71b39d1782d4769ea4bc201e1e2191521e824c3ff60bf3c6706391b`. P numbers are line numbers.
- V denotes the independent referee's `VERDICT.md`, SHA-256 `171d1270eef5b50de28688fb61f81d0131ad9584b0c83b19adb8a8e71018ca5c`. V numbers are the referee's step numbers, which follow P's steps; V's step $k$ is on line $k+10$ (steps 1–3), $k+13$ (4–9), $k+16$ (10–15), $k+19$ (16–19), $k+22$ (20–23), $k+25$ (24–26), $k+28$ (27–33) or $k+31$ (34–37).
- RR denotes the referee's certified statement in `RESULT.md`, SHA-256 `791c836eeb3602c2588d3a37d8bf2237db3aa662ec23251844ea42561cc7b90e`. RR numbers are line numbers.
- PA denotes the referee's literature comparison `PRIORART.md`, SHA-256 `cc56363a2ad413a2719ea1c5bd1a99ea0c45260ae7d2d7bf90fce2a443d7a9a4`.
- RT denotes the referee's adversarial ledger `ROUTES.md`, SHA-256 `a366abdda64127ca59160e74eee184fe4398dba3641c6e5545fff51088dbdb51`, and RA the proof's own route ledger `ROUTES.md`, SHA-256 `663015b026f0e0ef364a238bfba43ae41086578d8784cd98ab0fbfd7d8ebddf0`.

## Displayed statements

Page numbers refer to the accompanying PDF. The paired line numbers refer to [PROOF.md](PROOF.md) and [report.tex](../report/report.tex), in that order, at the anchor or the display.

| Item | Page | Proof / TeX lines | P lines (step) | V step | Dependency or clarification |
|---|---:|---|---|---|---|
| [Theorem A](PROOF.md#thm-main) | 1 | 21 / 77–78 | 56 (Draft theorem), 138–142 (step 36) | 34–37; RR 3 | The certified statement of RR 3, with the model stated as in RR and P 5. The instance $\rho=11/10$, $k=6$, $c_\rho=\gamma/(8\cdot44^2)$ is RR 3 and V 34, 36. The proof uses only the chain 1–2, 16–18, 20–26, 27–33, 34–37 (V lines 3–7). |
| [Import, step 2](PROOF.md#eq-import) | 3 | 36–38 / 99–102 | 10 (step 2) | 2; PA table row 1 | Stated as in PA: binary AND/OR, literals at depth zero, some absolute $\gamma>0$, all large $m$, no size or uniformity hypothesis. The $-1$ is the direct-edge OR of V 2. Additive constants and base changes are absorbed (V 2). |
| [Proposition 1](PROOF.md#prop-1) | 3 | 47 / 109–110 | 15 | 4–8 | Unchanged statement. Cruz states the size part (PA, Cruz row); the text says so. |
| [Corollary 2](PROOF.md#cor-2) | 4 | 59–61 / 123–127 | 25–27 | 9 | Unchanged, except that the source's reference to its task statement becomes "in the model of §1". |
| [Proposition 3](PROOF.md#prop-3) and its hypothesis display | 4 | 69–79 / 135–144 | 33–41 | 10–15 | Unchanged. |
| [(1)](PROOF.md#eq-1) | 4 | 75–77 / 141–143 | 37–39 | 12–14 | Unchanged formula. |
| [Lemma 4](PROOF.md#lem-4) | 6 | 98 / 164–165 | 60 | 16–18 | "Nondecreasing integer" becomes "nondecreasing integer function of the input"; no change of content. |
| [Lemma 5](PROOF.md#lem-5), [$A(b,\eta)$](PROOF.md#eq-A) | 6 | 111–115 / 179–183 | 71–73 | 20–22 | Unchanged formula. |
| [(2)](PROOF.md#eq-2) | 7 | 117–123 / 184–188 | 75–79 | 20–23 | Unchanged. "Simultaneously for every" test is kept. |
| [Lemma 6](PROOF.md#lem-6), [(3)](PROOF.md#eq-3) | 7 | 134–138 / 199–203 | 88–90 | 24–26 | Unchanged statement and formula; the sequence hypotheses are rephrased in one sentence. |
| [Lemma 7](PROOF.md#lem-7), [(4)](PROOF.md#eq-4) | 8 | 150–156 / 216–221 | 100–104 | 27–33 | Unchanged. "Positive variable projection" becomes "projection by positive variables and constants" (P 116–120 use constants). |
| [(5)](PROOF.md#eq-5) | 8 | 158–160 / 222–224 | 104–107 | 27 | Unchanged. |
| [$\lvert A_v\rvert$ bound, step 27](PROOF.md#eq-Av) | 8 | 165–167 / 229–231 | 111–113 | 27 | Adds the simplified right side $m^{d_0-1}B^{d_0-2}/d_0$ given in V 27. |
| [Arc rule, step 28](PROOF.md#eq-arc) | 9 | 171–173 / 234–236 | 116–118 | 28 | Unchanged. |
| [Parameters, step 34](PROOF.md#eq-params) | 10 | 186–188 / 251–254 | 131–135 | 34 | Unchanged display. The text adds the $k=6$ values $n_\star\le132m^{44}$, $K\ge m^{53}/36$ and the gap $23/220$ from V 34. |
| [Final inequality, step 36](PROOF.md#eq-final) | 10 | 192–194 / 257–260 | 138–142 | 36 | Unchanged display. The text adds the ceiling bounds $12L+1$, $2L+4$, the total $44L+17$ and the failure condition $c_kn^{\beta/\alpha-\rho}>4$ from V 36. |

## Clarifications from the referee applied in the text

These are additions or rewordings inside numbered steps. Each is a statement of the referee report; none changes a claim of the reviewed proof.

| Step | Clarification | Source |
|---|---|---|
| 1 | The arc count $p+p+p(p-1)$ and the walk-shortening argument. | V 1 |
| 2 | Exact form of the import, the depth-$r+1$ reduction, absorption of constants, no numerical $\gamma$, no role for depth-zero negative literals. | V 2; PA 11 and 16 |
| 3 | Each squaring costs at most $1+\lceil\log n\rceil$ levels and $O(n^3)$ gates. | V 3 |
| 5 | No monotonicity of $B$ in $z$ is assumed at this point. | V 5 |
| 7 | The OR-list formulation of the induction. | V 7 |
| 9 | $p\ge n^\delta(1-2/n)-1\ge n^\delta/2$; paths cannot change blocks. | V 9 |
| 11 | The projection preserves binary joins. Equality $kp=n-2$ is attained by the parallel construction. | V 11 |
| 13 | Failure of (1) makes the family strictly larger than the binomial sum. | V 13 |
| 15 | $\log(h+2)\ge(\varepsilon/2)\log n$; the bound $h\,p^{h-1}$; the obstruction concerns a single embedding with the stated completeness, which §8 does not provide. | V 15 |
| 16 | After pruning, retained NOT inputs have depth at most $D$. The case $q=0$ is included. | V 16 |
| 17 | Among NOT outputs, only earlier ones can affect the input of NOT $i$. | V 17 |
| 18 | The win/lose rule for threshold bits. | V 18 |
| 19 | The unsigned sum $W=\sum_t[W\ge t]$ is the identity used in step 25. | V 19 |
| 20 | Payoff equivalence under the product of the marginals and the separation argument (nonnegative coefficients, normalization). | V 20 |
| 21 | The constant-bit probability lies in $[0,1]$. | V 21 |
| 22 | The bias formula $z(3/2-2z^2)$, $3e_{\text{new}}\le(3e)^2$, and the trivial case $\eta=1$. | V 22 |
| 23 | The random circuit is shared by all inputs. The union bound needs no independence across inputs. | V 23 |
| 24 | A single pair $P,Q$ is fixed before sampling. | V 24 |
| 25 | Constants and repeated variables cost no levels; context chosen from history can fail, with the $22/9$ example. | V 25; RT first section, lines 5–27 |
| 28 | A labelled arc determines the two states as well as the direction and start. | V 28 |
| 30 | The sum of the nonnegative deficits vanishes. | V 30 |
| 32 | There are $J=K+2\lvert V\rvert$ blocks and $2J$ moves. | V 32 |
| 33 | The layers contribute $(m+1)m(2mB)^{d_0}$ vertices. Relabelling and padding preserve the projection. | V 33 |
| 35 | $c_k=2^{-\beta}C_k^{-\beta/\alpha}/k^2$; $\log m\ge L/(2\alpha)$ once $L\ge2(\log C_k+\alpha)$; $m\ge\max(3,m_0)$; no perfect-power assumption. | V 35 |
| 37 | At $q=\lfloor2\log n\rfloor$, $M\ge n^2\ge J\ge K$, so (3) is vacuous; no endpoint counterexample follows. | V 37 |

## Text outside the numbered steps

| Item | Source |
|---|---|
| §1 model paragraph | P 5, 9 and RR 3 |
| §1 "Scope" and §10 "Average case" (exact versus average case) | P 84 (step 23), V 23, PA Rossman row |
| §1 "What comes from prior work" and §11 "Related work" | PA 5–16, 20–37, 43–65, 69–87 |
| §3 sentence crediting Cruz with the size part of Proposition 1 | PA, Cruz row |
| §10 endpoint deduction and fixed additive saving | PA "Endpoint deduction" |
| §10 "Disjunction transfer" | P 48 (step 15), P 29 (step 9); V 15 |
| §11 boundary-cover form of the charge | PA "Boundary cover gives a shorter form of the charge" |
| §11 origin grouping, $m^{60}/6$ activations | PA "The geometric overlap is stronger than the quoted parameter range" |
| §11 other related work | PA 11–12, 20–22, 30, 43–48, 55, 61–65 |
| §12 finite checks | RR 14, V 72, PA 89 and the two sets of check programs. The release adds a runner and a combined transcript. Program edits are listed in [checks/README.md](../checks/README.md#changes-for-this-release) |
| §13 status | RR 3–7, V 5 and 70–74, PA 5, 11, 16 and 87. The AI, human review and Lean disclosures describe the report’s status. |
| Sign check, Counterchecks, Hand check, Scale | P 67, 50, 127, 96 |
| Appendix A, R1–R8 | RA R1–R8, as supported in RT "Draft routes R1–R8", lines 43–54 |
| Appendix A, context chosen from the history; R5 game value; R6 common-norm example | RT first and second sections, lines 5–37. See also the referee’s checks/game.py, lines 21–56 and 109–151, and checks/geometry.py, lines 127–151 |
