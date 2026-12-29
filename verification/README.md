# Finite checks

From the root use Python 3.10 or later with NumPy and assertions enabled.

```sh
python3 verification/check.py
```

Expected output to rounding precision

```text
L=2, unscaled gap 0.11764706, sign quotient 0.38732094
L=3, unscaled gap 0.02461449, sign quotient 0.12868026
20 clock comparisons passed
```

The script enumerates every row prefix and checks both ghost orientations against integer weights. It constructs the unscaled heat-bath matrix from conditional vectors, checks its kernel, tests the two-sided shell identity for single-site changes and compares the sign quotient with a dense eigensolve.

For five clock lengths and four deficits it checks legal clean and one-wrong-bit matrices in the gate-removed frame against the two gap bounds. The zero eigenvalue of the unpenalized block would be duplicated by omitting input checks. The tests exercise finite identities. They do not implement the full Pfaffian algorithm, certify large deviations or extrapolate an exponent. See the [proof](../science/README.md).
