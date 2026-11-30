# IB Math EE 2026: RSA and the quantum threat

My IB Extended Essay in Mathematics (2026): "The security of the RSA cryptosystem in a modern quantum threat landscape".

- `extended_euclidean.py`: finds the private key d from e and φ(n)
- `modular_exponentiation.py`: fast m^e mod n by repeated squaring
- `exponentiation_complexity.py`: naive vs square-and-multiply
- `factoring_complexity.py`: Pollard's rho vs the general number field sieve

Full write-up: `extended-essay.pdf`

Note: Figure 2 uses a simplified GNFS formula; the real curve is much steeper.

Needs Python 3, numpy and matplotlib.
