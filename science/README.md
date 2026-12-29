# How accuracy controls the largest possible gap

At low temperature a free Ising square chooses either sign of magnetization. One spin update can mix those populations only through rare, nearly balanced configurations. A quantum interaction can have either sign and can reach distant spins. How much of the obstruction remains if it may also change the wavefunction a little?

## Model

On the $`L\times L`$ square with open edges let $`n=L^2`$, $`x_i=\pm1`$, $`K=\beta J=\ln 2`$ and

```math
p(x)=Z^{-1}\exp\left(K\sum_{\langle i,j\rangle}x_ix_j\right),\qquad
|G\rangle=\sum_x\sqrt{p(x)}\,|x\rangle .
```

Count each nearest-neighbor bond once. There is no field, fixed exterior or periodic wrap. Use the computational basis on the data and allow any finite number of extra qubits. Write $`H=\sum_X h_X`$ with Hermitian terms on at most five qubits each. For **each** data or auxiliary qubit $`i`$ require $`\sum_{X\ni i}\|h_X\|\le1`$ in operator norm. There is no geometric restriction, sign condition or prescribed path.

For fixed $`a>0`$ take the supremum $`\Delta_*(L,a)`$ of the first spectral gap over such finite systems with a unique ground vector $`|\psi\rangle`$ and

```math
F=\langle G|\mathrm{Tr}_{\mathrm{aux}}(|\psi\rangle\langle\psi|)|G\rangle
\ge 1-e^{-aL}.
```

Thus the budget concerns **squared** fidelity. The gap counts excited states on the whole system.

## Theorem

```math
\lim_{L\to\infty}-L^{-1}\ln \Delta_*(L,a)
=\min\{a,\sigma\},\qquad
\sigma=2K+\ln\tanh K=\ln(12/5).
```

All logs are natural. Exact fidelity has exponent $`\sigma`$ too. Here is the proof in three parts.

1. [A local change crosses the cut at both ends](interface.md) gives $`\Delta\le O(L^2)[e^{-\sigma L+o(L)}+e^{-aL}]`$, uniformly in the auxiliary space.
2. [An exact parent](interface.md#exact-parent) realizes the equilibrium exponent even at zero error.
3. [A circuit with a weighted clock](clock.md) realizes at least $`e^{-aL}/\mathrm{poly}(L)`$ with the allowed error. Taking the better construction matches the upper bound, including at equality.

For instance $`a=1/2`$ allows improvement at exponential scale over the exact state. At $`a=1`$ the equilibrium exponent already wins. The flexible branch can use nongeometric interactions and small matrix elements specified to high precision. The result determines neither the best prefactor nor the time to prepare a state by a specified dynamics.
