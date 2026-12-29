# Thirty milestones

[Study route and rationale](README.md) · [Textbook bridge](bridge.md)

## Background

| Step | Question | Understanding target | Builds on |
|---|---|---|---|
| 1 | [What is a free edge?](../science/README.md) | Count each bond once and remove the exterior spins. | — |
| 2 | [What does one update see?](bridge.md) | Condition on the neighbor sum and normalize two weights. | 1 |
| 3 | [Which symmetry survives?](../science/interface.md) | Pair reversed configurations and isolate ties on even squares. | 1 |
| 4 | [Why take square roots?](../science/README.md) | Recover the exact classical law by a basis measurement. | 1 |
| 5 | [How do gaps transform?](bridge.md) | Map weighted functions isometrically into amplitudes. | 2, 4 |
| 6 | [Which test vector works?](../science/interface.md) | Center a multiplier and identify its norm with a variance. | 3, 5 |
| 7 | [What is a bottleneck?](bridge.md) | Connect a sign cut to low mass near zero magnetization. | 3, 6 |
| 8 | [Which scale is fixed?](../science/README.md) | Compare site loads with total norm in the presence of spectators. | 1, 4 |
| 9 | [What counts as error?](../science/README.md) | Relate a projection on the data to squared fidelity after tracing auxiliaries. | 4 |
| 10 | [How do conditional rotations fit together?](../science/clock.md) | Multiply branch amplitudes along one string and undo arithmetic. | 2, 4 |
| 11 | [How is time encoded?](../science/clock.md) | Identify the adjacent clock words and the legal subspace. | 10 |
| 12 | [What must a matching theorem show?](../science/README.md) | Combine the cut, load and accuracy constraints with a full-system gap requirement. | 6–11 |

## Building the result

| Step | Question | Understanding target | Builds on |
|---|---|---|---|
| 13 | [How rare is the cut?](../science/interface.md) | Translate normalized magnetization and axis tension to total spin and the side-length exponent. | 7, 12 |
| 14 | [Why thicken the shell?](../science/interface.md) | Count preimages and bound the cost of finitely many flips. | 13 |
| 15 | [Which entries change sign?](../science/interface.md) | Locate both endpoints of an allowed transition in the shell. | 8, 14 |
| 16 | [Can spectators help?](../science/interface.md) | Cancel terms supported only on auxiliaries and charge the rest to data sites. | 8, 15 |
| 17 | [Where does the squared error enter?](../science/interface.md) | Project the residual before squaring the norm and compare with a trace-distance estimate. | 9, 15 |
| 18 | [Why is the denominator safe?](../science/interface.md) | Use spin reversal, small ties and fidelity to bound the sign variance. | 3, 17 |
| 19 | [What limits the best gap?](../science/interface.md) | Combine the Rayleigh quotient and shell probability uniformly over auxiliary sizes. | 16–18 |
| 20 | [How local is the exact parent?](../science/interface.md) | Conjugate conditional expectation, count controlled sites and rescale by five. | 5, 8 |
| 21 | [When is the exact state enough?](../science/interface.md) | Match the heat-bath gap to the upper bound at and above the threshold. | 19, 20 |
| 22 | [Does conditioning break planarity?](../science/clock.md) | Contract a connected prefix to a ghost and explain the factor two. | 10 |
| 23 | [Where is exact arithmetic needed?](../science/clock.md) | Track signed even subgraphs through the matching gadget and bound the bit cost. | 22 |
| 24 | [How accurate must each rotation be?](../science/clock.md) | Telescope the circuit error and choose precision linear in the side length up to logs. | 9, 23 |
| 25 | [Why weight the last time heavily?](../science/clock.md) | Split the error budget between the clock and the terminal state. | 11, 24 |
| 26 | [Which terms ensure uniqueness?](../science/clock.md) | Verify the legal clock, propagation projectors and clean initial condition. | 11, 25 |
| 27 | [What would break without the input check?](../science/clock.md) | Construct a second zero mode and compute its energy with one wrong bit penalized. | 26 |
| 28 | [How small can the full gap be?](../science/clock.md) | Remove the circuit gates and use a telescoping estimate on vectors orthogonal to the ground state. | 26, 27 |
| 29 | [What do small instances check?](../verification/README.md) | Compare numerical Rayleigh quotients and clock eigenvalues with the analytic inequalities. | 19, 28 |
| 30 | [Which exponent survives optimization?](../science/README.md) | Account for incident-load rescaling, combine both constructions and explain why no running time follows. | 21, 28, 29 |
