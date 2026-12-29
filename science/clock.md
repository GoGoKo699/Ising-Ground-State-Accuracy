# From conditional probabilities to a weighted clock

[Theorem](README.md) · [Converse and exact parent](interface.md) · [Prior work](../references/RELATED_WORK.md)

Write $`\epsilon=e^{-aL}`$. First prepare a nearly exact pure state with a polynomial circuit. Encode the computation with terminal probability $`1-\epsilon/2`$. The main spectral issue is a history that starts from a **wrong** input.

## Computing coherent conditionals

Write the spins row by row. For each previously written string, compute the two partition sums for that prefix extended by the next sign. Divide each by their sum to obtain conditional probabilities. Rotate a fresh qubit to their positive square-root amplitudes, then undo the arithmetic using the previous prefix. The probability chain rule gives the desired amplitudes.

Every extended prefix is connected. Contract it along a tree to one ghost spin $`g`$. Keep the weights of all internal bonds as a scalar. For assigned spin $`s_i`$, replace that spin by $`s_i g`$ on each outgoing edge. The planar graph may have signed couplings and parallel edges but has no field. The contribution at $`g=-1`$ equals that at $`g=+1`$ by flipping all free spins. Divide by two and keep the scalar, which may differ between extensions.

At $`K=\ln2`$ multiply each edge weight by two to obtain integers 4 and 1. The partition sum has $`O(n)`$ bits. Here are details on exact planar evaluation. Expand each original exterior or ghost edge factor as its average times $`1+w_e x_i x_j`$ with $`w_e=\pm3/5`$. Summing over spins retains even-degree subsets and contributes a factor of two per vertex. Split any high-degree vertex into a planar trivalent tree of internal weights one. Each allowed subset extends uniquely by subtree parity.

Replace a degree-three vertex by a triangle of ports, a degree-two vertex by a pair joined by one edge, and a degree-one vertex by a single port. Internal matching edges have weight one. Use a connecting edge in the matching when the corresponding expansion edge is **absent**. The remaining ports number zero or two per gadget and match uniquely. Use reciprocal connecting weights and multiply by the product of all expansion weights. Isolated vertices contribute only the spin-sum factor. The planar matching Pfaffian theorem now gives the answer. The matching for the empty subset fixes the uniform combinatorial sign. Negative edge weights cause no approximation. After clearing denominators, polynomial matrix size and the determinant bound give polynomial bit sizes of minors. Fraction-free elimination suffices.

The graph and orientation can be fixed per prefix length. Evaluate ratios and rotation angles by reversible arithmetic. Additive error $`h^2`$ in probability changes the square-root pair in Euclidean norm by at most $`\sqrt2 h`$. Bisect the first quadrant using sine squared to precision $`O(h^2)`$, terminating on a near tie or an interval of length $`h`$. This costs polynomial time in $`\log(1/h)`$ with standard multiple-precision Taylor evaluation. Use digit-controlled rotations and uncompute. Choose the errors small enough that each conditional rotation differs by at most $`\sqrt{\epsilon/2}/n`$ in operator norm uniformly over prefixes. Only $`O(L+\log n)`$ bits are needed for fixed $`a`$. A telescoping product gives squared state distance at most $`\epsilon/2`$, hence at most that much infidelity. Reversible Boolean operations and controlled rotations decompose into polynomially many one- and two-qubit gates. The model allows arbitrary real local matrices.

## Weighted propagation

Let the gates be $`U_1,\ldots,U_T`$, padding to $`T\ge 2`$, and put $`V_0=I`$, $`V_t=U_t\cdots U_1`$. Take $`\delta=\epsilon/2`$ and $`T`$ clock qubits with legal words $`|t\rangle=|1^t0^{T-t}\rangle`$. Set

```math
\pi_t=\delta/T\quad(0\le t\lt T),\qquad \pi_T=1-\delta .
```

Penalize each adjacent clock pattern 01 by its projector. Penalize each nonzero input bit by its one-projector conditioned on clock bit one being zero. These terms check the input only at legal time zero. For edge $`t-1\to t`$, condition on clock bits $`t-1,t+1`$ being 1,0 respectively, using fixed sentinels 1 and 0 just outside the clock. On bit $`t`$ in order 0,1 and the gate support use

```math
\frac1{\pi_{t-1}+\pi_t}
\begin{pmatrix}
\pi_t I&-\sqrt{\pi_{t-1}\pi_t}U_t^\dagger\\
-\sqrt{\pi_{t-1}\pi_t}U_t&\pi_{t-1}I
\end{pmatrix}.
```

Each term is a projector on at most five qubits. Legal words are invariant because the only allowed flip exchanges precisely these two clock times. By Hermiticity the illegal subspace is invariant too, with energy at least one. On legal words the propagation kernel consists of histories $`\sum_t\sqrt{\pi_t}|t\rangle V_t|y\rangle`$. Input penalties select exactly the all-zero input. Tracing out the clock gives a mixture whose terminal contribution alone ensures fidelity at least $`(1-\delta)(1-\epsilon/2)\ge1-\epsilon`$.

## Why one power of the error suffices

Take a legal vector $`x=\sum_t\sqrt{\pi_t}|t\rangle V_t y_t`$ orthogonal to the clean history. Write $`P_0`$ for the clean input projector, $`D=\sum_{t=1}^T\|y_t-y_{t-1}\|^2`$ and $`B=\|(I-P_0)y_0\|^2`$. The propagation coefficients are $`\pi_t\pi_{t-1}/(\pi_t+\pi_{t-1})\ge\delta/(2T)`$, and the input penalty counts Hamming weight. Thus

```math
\langle x,H x\rangle\ge\frac{\delta}{2T}D+\frac{\delta}{T}B .
```

Subtracting a clean history can only increase squared norm by orthogonality. Subtract the history generated by $`P_0 y_0`$, then telescope and use Cauchy–Schwarz.

```math
\|x\|^2\le\sum_t\pi_t\|y_t-P_0 y_0\|^2
\le 2T D+2B .
```

The gap before rescaling is at least $`\delta/(4T^2)`$. A constant history in this frame starting with a single wrong bit has energy $`\delta/T`$. Omitting the input check leaves it at zero. A gap estimate restricted to correctly initialized computations misses this state.

Finally divide by the number of projector terms. This polynomial factor bounds every incident load by one even on the clock bit shared by all input penalties. Together with the [exact parent](interface.md#exact-parent) this proves both regimes of the [theorem](README.md).
