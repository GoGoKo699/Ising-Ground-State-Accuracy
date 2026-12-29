# The magnetization cut and the exact parent

[Model and theorem](README.md) · [Weighted clock](clock.md) · [Sources and conventions](../references/RELATED_WORK.md)

## Classical inputs

Let $`M=\sum_i x_i`$ be the **total** spin. Two free-square results of Cesi, Guadagni, Martinelli and Schonmann enter. We state the weaker forms sufficient here. For the two-dimensional nearest-neighbor ferromagnet at zero field and fixed $`K>K_c=\tfrac12\ln(1+\sqrt2)`$,

```math
p(|M|\le 3)\le e^{-\sigma L+o(L)},\qquad
\mathrm{gap}(-\mathcal L)=e^{-\sigma L+o(L)} .
```

Here $`\mathcal L`$ updates each site at rate one by its conditional Gibbs distribution. The coefficient is the reduced tension along a lattice axis. Using a total update rate of one changes the gap by $`1/n`$. Switching among standard reversible single-spin rates bounded above and below at this fixed temperature changes the Dirichlet form only by constant factors. For the first bound one may use the estimate with any fixed relative loss in the exponent and then send that loss to zero. At our coupling $`\tanh K=3/5`$ and $`e^{2K}=4`$.

The shell $`B=\{|M|\le 10\}`$ satisfies the same exponential upper bound. Flip up to five majority spins by a deterministic rule until $`|M|\le 3`$. Each flip changes the log weight by at most $`8K`$, and an image has at most $`\sum_{d=0}^5\binom nd`$ preimages. Neither factor changes the rate.

## The two ends of a matrix element

Let $`S`$ multiply data strings by $`+1`$ for $`M\ge0`$ and $`-1`$ otherwise. Extend $`S`$ and the shell projection $`P`$ by identity on the extra qubits. In the target, the expectation of $`S`$ equals the tie probability by spin reversal. The reduced state has trace distance at most $`\sqrt{1-F}`$ from the target, so $`\mathrm{Var}_\psi S=1-o(1)`$.

A nonzero matrix element of $`h_X`$ changes at most five data spins, hence changes $`M`$ by at most ten. If its two signs differ, both endpoints belong to $`B`$. This proves the operator identity

```math
Sh_XS-h_X=P(Sh_XS-h_X)P .
```

Terms acting only on auxiliaries cancel. The sum of norms of the rest is at most $`n`$ by charging each such term to a data qubit in its support. Subtract the ground component from $`S|\psi\rangle`$. The variational principle gives

```math
\Delta\,\mathrm{Var}_\psi S
\le \langle\psi|SHS-H|\psi\rangle
\le 2n\|P\psi\|^2 .
```

Projecting the ground vector onto $`|G\rangle`$ on the data leaves a product component of norm $`\sqrt F`$ and a residual of norm $`\sqrt{1-F}`$. Thus $`\|P\psi\|\le\sqrt{p(B)}+\sqrt{1-F}`$. Squaring and using $`(u+v)^2\le2(u^2+v^2)`$ proves the bound. Using trace distance alone for the shell would lose a factor of two in the accuracy exponent. No bandwidth bound on the hidden system was used.

## Exact parent

Let $`P_i`$ average a function over spin $`i`$ conditional on the others. Then $`-\mathcal L=\sum_i(I-P_i)`$ on $`L^2(p)`$. The isometry $`f\mapsto\sum_x\sqrt{p(x)}f(x)|x\rangle`$ conjugates each $`P_i`$ into a projector controlled by the neighbors of $`i`$. For neighbor sum $`b`$ it projects the central spin onto

```math
|v_b\rangle=\frac{\sum_{s=\pm1}e^{Ksb/2}|s\rangle}{\sqrt{2\cosh(Kb)}} .
```

The conjugated positive terms annihilate $`|G\rangle`$. The kernel is one-dimensional since every single flip has positive probability and connects the configuration cube. Each site belongs to at most five terms of norm one. Divide the sum by five. Its gap is precisely the classical gap divided by five, proving the exact-state branch.
