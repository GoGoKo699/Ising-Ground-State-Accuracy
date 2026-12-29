# Ising ground-state accuracy

**How large can the spectral gap be if the ground state may differ slightly from a coherent Ising state?** On a free square of side $`L`$ at $`\beta J=\ln 2`$, the threshold is set by an interface free energy. For squared infidelity at most $`e^{-aL}`$, fixed $`a>0`$, the optimal gap satisfies

```math
\Delta_*=\exp[-L\min\{a,\ln(12/5)\}+o(L)].
```

| Accuracy regime | Gap exponent | Matching construction |
|---|---|---|
| $`0\lt a\lt\ln(12/5)`$ | $`a`$ | [Weighted computation history](science/clock.md) |
| $`a\ge\ln(12/5)`$ or exact | $`\ln(12/5)`$ | [Conditional spin projectors](science/interface.md#exact-parent) |

The target has amplitudes equal to square roots of Gibbs probabilities. Optimize over unique ground states with any finite number of auxiliary qubits, interactions on at most five qubits and total incident operator norm at most one per qubit. Interactions can span arbitrary distances. The comparison concerns a static spectrum. No preparation time or annealing path is implied.

## Reading routes

* Start with the [theorem](science/README.md). The [magnetization argument](science/interface.md) bounds every parent. The [clock proof](science/clock.md) includes the planar computation and wrong-input bound.
* See [related work](references/RELATED_WORK.md) and the [bibliography](references/sources.bib) for the classical inputs and prior algorithms.
* Use the [learning guide](learning/README.md), [textbook bridge](learning/bridge.md), [30 milestones](learning/milestones.md) and [reading index](llms.txt).

Run `python3 verification/check.py` with NumPy. [Finite checks](verification/README.md) explain the values and limitations.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
