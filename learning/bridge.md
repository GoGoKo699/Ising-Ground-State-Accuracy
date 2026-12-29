# From a spin update to a Hamiltonian

The educational anchor is David A. Levin and Yuval Peres, with contributions by Elizabeth L. Wilmer, [Markov Chains and Mixing Times, second edition](https://pages.uoregon.edu/dlevin/MARKOV/). Use the [author-hosted text](https://pages.uoregon.edu/dlevin/MARKOV/markovmixing.pdf).

| Reading | Carry into this problem |
|---|---|
| §3.3.5 and Chapter 15 on the Ising model | Compare the probabilities of the two values of a spin with all other spins fixed. Convert random-site selection into rate one per site by multiplying the generator by the number of spins. |
| [§7.2 on bottlenecks](https://pages.uoregon.edu/dlevin/MARKOV/mcmt2e.pdf#page=105) | Use the magnetization cut as a partition of the state space. Identify its boundary before estimating its probability. |

For a reversible chain, multiply a function by the square root of its stationary weight. This turns the constant function into the target vector and conditional averaging into an orthogonal projector. The [exact parent](../science/interface.md#exact-parent) makes that calculation explicit.

For general quantum interactions the matrix need not define transition probabilities. Replace flux by the energy cost of changing the sign on one side of the cut. In the [clock construction](../science/clock.md) the analogous weighted differences occur along circuit time. The textbook supplies classical intuition. The sharp interface inputs have [separate sources](../references/RELATED_WORK.md), and the optimization over parents is developed here.
