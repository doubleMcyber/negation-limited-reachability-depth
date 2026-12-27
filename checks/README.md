# Finite checks

Run from the repository root with a POSIX shell and Python 3.9 or newer.

~~~sh
./checks/run_all.sh
~~~

[The runner](run_all.sh) uses `PYTHON` if set and `python3` otherwise. It runs the seven programs and ten negative controls serially, each in a fresh interpreter started with `-E -s -B` (Python environment variables and user site packages ignored, no bytecode written). It uses only the standard library, downloads nothing and writes no files. Assertions must stay enabled; do not use `-O`. Each positive run must exit zero with no output on standard error. Each negative run must exit one with an `AssertionError`. The runner labels every run, collects the standard output of all runs and the final assertion line of each negative run, and compares the result with [expected.txt](expected.txt) byte for byte. Any difference fails the run. The whole replay takes a few seconds.

To examine one witness, run a program directly from this folder. The second command deliberately fails.

~~~sh
cd checks
python3 -B grid.py
python3 -B grid.py bad-switch
~~~

**These checks test finite instances only.** They do not establish Theorem A or any other asymptotic statement, they do not check the imported theorem of Karchmer and Wigderson, and they do not verify the minimax argument of step 20. Each negative control shows that a specific error would be detected. The mathematical argument is in the [proof](../proofs/PROOF.md).

## Programs

[two_paths.py](two_paths.py), route R1 and the NOT count. On four free arcs of a four-vertex graph (two disjoint two-arc paths), it enumerates all 16 inputs, all 81 partial restrictions and all 168 monotone predicates on four bits. A restriction that keeps one copy free and computes exactly that copy is checked on all completions; ten restrictions qualify. For each predicate it counts the qualifying restrictions that also fix the predicate's negation; sixteen predicates have none. This is the finite version of [route R1](../proofs/PROOF.md#appendix-a): constant restrictions preserving a copy need not fix a NOT, which is why step 6 uses a repair term. It also checks that one shared NOT of $a\vee b$ counts once while its De Morgan expansion counts two.

[transfer.py](transfer.py), steps 5–8. Four independent copies of $H_3$ (one internal vertex, two arcs each). A formula and a shared DAG, each with two NOT gates, compute their OR on all 256 inputs. The program removes both NOT gates as in steps 5–7 and checks the reduced circuits on all 16 and 4 surviving settings. The shared example starts at depth six with eight binary gates; unfolding it first gives eleven binary gates and four NOT occurrences (step 8), while eliminating first leaves depth four, nine binary gates and no NOT. In the tree case counts agree before and after unfolding.

[grid.py](grid.py), steps 28–32. The layered construction with directions $(1,2)$ and $(2,1)$ in dimension two, $B=2$. For $m=3$ there are six data blocks and four selectors, 20 variable bits in all, and reachability is computed for all $2^{20}$ assignments at once using one bit of a large integer per assignment. For each direction, all 36,864 assignments with both its selectors accepting and both others rejecting give the OR of its data blocks. All 847,872 assignments without an accepting entrance or exit reject. All $3^{10}=59{,}049$ choices of negative blocks give exactly six forced activations in the 20-move schedule of step 32. For $m=4$ a separate search checks 8 data positions, 64 assignments and two backgrounds, with off-direction data all zero or all one. The construction also asserts no arc collisions and the exact multiplicity of every variable.

[transcript.py](transcript.py), steps 16–18, 22 and 34. Every pre-NOT signal and the output are taken as arbitrary increasing functions of the raw bits and the earlier NOT outputs, which models sharing semantically. All 20,160 choices with two raw bits and two NOT gates and all 60,480 with one raw bit and three NOT gates are tried on all inputs and thresholds: the frozen comparison of steps 17–18 must equal $[W\ge t]$ and be monotone (2,580,480 comparisons). The program also checks the examples of routes R3 and R4, the bias inequality of step 22 at 1,001 rational points, $(3/4)^4<1/2$, the exponent identities of step 34 for $3\le k\le100$, the vertex bound at $m\in\{3,4,7,100\}$, $53/44>11/10$, and $\beta/\alpha>2-1/j$ for $k=6j$, $2\le j\le1000$.

[game.py](game.py), steps 20–25. On $H_4$, with four minimal paths and four maximal cuts, it enumerates all 38 binary monotone tests of depth at most one and certifies that the one-sided game value is exactly $1/6$, using an explicit mixture of tests verified on all 64 inputs. It then builds a binary DAG with 34 binary gates and two NOT gates for the OR of two $H_4$ blocks, checks it on all 4,096 inputs, checks all 32,768 frozen comparisons of Lemma 4, and computes the expected drop at the reset of one block: $4/9$ under the product law of step 24, and $22/9$ if the positive sample of the other block is copied, which exceeds $M\eta=7/6$ ([Appendix A](../proofs/PROOF.md#appendix-a)). The circuit has depth 11 and does not satisfy the asymptotic premise; it checks the local inequality only.

[geometry.py](geometry.py), steps 1, 10, 13 and 27–30. It checks $R_4=H_4\vee[\text{direct arc}]$ on all 65,536 four-vertex graphs including loops; that the maximal negatives of $H_5$ are exactly the eight cut graphs $Y(S)$ and that distinct pairs have accepting unions; the shattering bound of step 13 for $p=4$ over all families; and, for $m=5$, dimension three and $B=3$, that with every transition allowed regardless of state and bit, no off-direction arc lies on a route between an allowed start and an allowed end (1,486 off-direction arcs are reachable from the entry alone, none survives the exit test, and exactly 2,250 line steps survive).

[overlap.py](overlap.py), the comparisons in [PRIORART.md](../PRIORART.md). It checks the [boundary-cover form of the charge](../PRIORART.md#boundary-cover) on the two-NOT circuit of `game.py` (7 signals, 3,328 switching cube edges), the [origin grouping](../PRIORART.md#geometry) on 27 groups and six directions, and the weight-window substitution of the [endpoint deduction](../PRIORART.md#endpoint) on all 15 windows of each of the 168 monotone four-bit tables. It imports `game.py` and `geometry.py` from this folder.

## Negative controls

| Program | Argument | Error that must be detected |
|---|---|---|
| two_paths.py | `bad-bypass` | Claim that a restriction setting the first path to 11 still computes the second copy. The input 1100 accepts while the copy is 0. |
| two_paths.py | `bad-count` | Count the De Morgan expansion $\neg a\wedge\neg b$ as one NOT. |
| transfer.py | `bad-repair` | Remove the first NOT without the repair OR of step 6 (route R8). The circuit returns 0 at 0011 on the first two copies. |
| grid.py | `bad-slice` | Admit the off-slice start $(2,3)$ for direction $(1,2)$. A mixed path through $(4,4)$ accepts with every data block negative (route R6). |
| grid.py | `bad-switch` | Open the entry of one direction and the exit of the other. The same mixed path accepts (route R6). |
| transcript.py | `bad-sign` | Freeze NOT $i$ to $t_i$ instead of $1-t_i$ in step 17. The comparison is wrong at threshold $t=1$. |
| transcript.py | `bad-edge` | Assert that arc 32 is an arc of the path $X$ in route R4. It lies only in the cut $Y$. |
| game.py | `bad-context` | Assert the bound $M\eta=7/6$ when the context copies the other block's positive sample. The drop is $22/9$. |
| game.py | `two-sided` | Assert a two-sided version of (2). The test $ae$ has difference $-1/2$. |
| geometry.py | `unequal-norm` | Drop the common-norm condition of step 27. With directions $(1,3),(2,2),(3,1)$ and only $(2,2)$ selected, negative blocks give an accepting path. |

## Changes for this release

The programs are the finite checks of the reviewed proof and of the independent review, with two kinds of change. Each file starts with an SPDX license line. In `grid.py`, `geometry.py` and `overlap.py`, the calls `x.bit_count()` were replaced by a helper `popcount(x)` that returns `bin(x).count('1')`, because `int.bit_count` requires Python 3.10. The computations and the printed output are unchanged: [expected.txt](expected.txt) agrees line by line with the logs recorded at review time.
