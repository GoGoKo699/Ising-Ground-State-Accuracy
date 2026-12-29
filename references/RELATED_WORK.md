# Ingredients and contribution

## Classical inputs

The [free-square result of Cesi, Guadagni, Martinelli and Schonmann](https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=95-471) gives the ordered-phase relaxation exponent at zero field. The linked author abstract identifies the boundary conditions and axis tension. [Cesi, Maes and Martinelli, Theorem 4.4, pp. 333–334](https://fys.kuleuven.be/english/staff/christ/files/pdf/pub/1997/cmp97.pdf#page=11) records the small-magnetization inequality and credits Proposition 2.3 of that work. Their magnetization is a spatial average. Multiplying by volume gives the cutoff three used [here](../science/interface.md).

The tension in the exponent includes the inverse temperature. With bond energy $`J`$ and $`K=\beta J`$, the [axis formula](https://doi.org/10.1007/s10955-021-02738-w) is $`2K+\ln\tanh K`$ in these reduced units. Neither a periodic square nor a double interface enters. These classical theorems are inputs. The small numerical checks cannot establish them.

## Quantum parents and computation

[Pérez-García and coauthors](https://arxiv.org/abs/0707.2260) study local parents and classical spin constructions. [Crosson and Bowen](https://arxiv.org/abs/1703.10133) develop the ground-state isoperimetric method. [Bravyi, Carleo, Gosset and Liu](https://arxiv.org/abs/2207.07044) connect spectral gaps to classical sampling. Our sign multiplier uses a boundary argument in this tradition. Projecting both ends and charging only touched spins keeps the estimate uniform over arbitrary auxiliary systems at a specified reduced-state error.

[Liu and coauthors](https://arxiv.org/abs/2608.24382) describe planar autoregressive sampling by auxiliary spins and Kac–Ward evaluation. The [construction](../science/clock.md) gives the needed polynomial bit bound via the planar dimer method and makes the conditional procedure coherent. [Bausch and Crosson](https://arxiv.org/abs/1609.08571) analyze weighted computation histories. Here the endpoint deficit is exponentially small. The direct input-penalty estimate retains one power of that deficit.

These ingredients together yield matching exponents for an optimization over all allowed Hamiltonians. The comparison is scoped to the cited work. It makes no general priority claim and leaves geometric variants and prefactors unresolved. See the [bibliography](sources.bib).
