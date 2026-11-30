# Semaev S3 Rank Theory

**Exact Rank Distribution and Degeneracy of the Third Semaev Summation Polynomial over Finite Fields**

An experimental mathematics project studying the coefficient and evaluation matrix ranks of the third Semaev summation polynomial over finite fields. The repository accompanies the SER/SCR research series and contains exact algebraic proofs, finite-field counterexamples, symbolic verification, and reproducible experiments.

**Status:** research notes and reproducibility package; not peer reviewed. Priority and novelty of the results have not been established.

## Main results

Let $E: y^2=x^3+ax+b$ be a nonsingular short Weierstrass curve over $\mathbb F_p$, with $p>3$. Fix the third variable $z$ in the standard third summation polynomial $S_3(x,y,z)$.

| Result | Statement |
|---|---|
| Coefficient factorization | $S_3(x,y,z)=v(x)^T M(z)v(y)$, where $v(t)=(1,t,t^2)^T$ |
| Evaluation matrix | $A=V_X M(z)V_Y^T$ |
| Rank bound | $2\leq\operatorname{rank} M(z)\leq3$ |
| Exact evaluation rank | $\operatorname{rank} A=\operatorname{rank} M(z)$ if both node sets have at least three distinct elements |
| Rank-2 census | $(p-1)(p-2)$ nonsingular parameter triples |
| Rank-3 census | $p^3-2p^2+3p-2$ nonsingular parameter triples |
| Quadratic-character split | $(p-1)(p-2)/2$ rank-2 triples in each nonzero character class |
| Fixed-curve defect bound | At most six distinct exceptional field elements $z$ |

The census samples **all triples** $(a,b,z)$ uniformly, with nonsingular coefficient pairs retained. It does not sample elliptic-curve isomorphism classes uniformly, fix a single curve, or restrict all $z$ to rational point coordinates.

## Mathematical formulation

The standard third summation polynomial is

```math
S_3(x,y,z)=(x-y)^2z^2-2((x+y)(xy+a)+2b)z+(xy-a)^2-4b(x+y).
```

Its coefficient matrix is

```math
M(z)=\begin{pmatrix}
a^2-4bz & -2az-4b & z^2\\
-2az-4b & -2a-2z^2 & -2z\\
z^2 & -2z & 1
\end{pmatrix}.
```

The determinant is

```math
\det M(z)=2(z^6+5az^4+20bz^3-5a^2z^2-4abz-a^3-8b^2).
```

For nonsingular curves, rank two is equivalent to the determinant vanishing; otherwise the rank is three. For the complete proof, including the census and its quadratic-character refinement, see [Mathematical proofs](docs/THEORY.md).

## Reproduce the experiments

Python 3.10+ is recommended. Only the symbolic experiment requires SymPy. No GPU, SageMath, external data, or network access is needed after dependencies are installed.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` and use `python run_all.py`.

Individual experiments:

```bash
python experiments/ser_lab_v10.py
python experiments/ser_lab_v11.py
python experiments/scr_lab_v1.py
python experiments/scr_lab_v11.py
```

Run without the Python `-O` flag: the original experiments use assertions. The runner rejects optimized mode and saves fresh logs to `results/`.

## Reproduced results

| Experiment | Coverage |
|---|---|
| SER v0.10 | 650 evaluation matrices; symbolic identities |
| SER v0.11 | 435 general evaluation checks; 15,768 parameter triples in a separate census |
| SCR v1.0 | 212,275 triples across 11 prime fields; exact rank census |
| SCR v1.1 | 212,275 triples across the same fields; quadratic-character census |

The two SCR runs cover overlapping parameter triples and are not independent samples. All ranks are computed using exact finite-field arithmetic, not floating-point tolerances.

See [Experimental protocol](docs/EXPERIMENTS.md), [machine-readable rank census](results/rank_census.csv), and the saved logs in [results](results/).

## What this work does not establish

- A faster discrete logarithm algorithm, a private-key recovery method, or a break of secp256k1.
- A speedup for finding relations, solving polynomial systems, or inverting elliptic-curve scalar multiplication.
- A general bound on CP tensor rank or on arbitrary multi-variable tensor cuts.
- Scientific priority: the rank bound follows directly from polynomial degree, and the refinements require a dedicated literature review before any originality claim.

## Reference

Igor Semaev, *Summation polynomials and the discrete logarithm problem on elliptic curves*, IACR Cryptology ePrint Archive, Report 2004/031 (2004). https://eprint.iacr.org/2004/031

## Citation and contributions

For informal citation, use the repository title and the version or commit you actually accessed. See [contribution guidelines](CONTRIBUTING.md). Counterexamples, proof corrections, and independent reproducibility reports are welcome.

The repository is prepared for owner review. No license has been selected in this distribution; the repository owner should choose one before granting redistribution rights.
