<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="A layer of gold atoms that turns into a random forest on the same lattice">
</picture>

Physicist, finishing a degree at UNED (Madrid). I work on physics simulations and on open problems in mathematics whose answers can be checked exactly, by recomputation or by a proof in Lean. Right now I am simulating the optical properties of gold and silver nanoparticles. The projects under Mathematics and Computation were done largely with AI agents, under my direction.

## Physics

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/nanoparticle-dark.svg">
  <img src="assets/nanoparticle-light.svg" align="right" width="24%" alt="A gold nanoparticle in the shape of a truncated octahedron">
</picture>

**Optical properties of gold and silver nanoparticles**<br>Degree thesis, in progress. Quantum simulations (DFTB) of clusters with tens to more than 2,000 atoms, from geometry to optical spectrum. I found a flaw in a published parameter set and built a first corrected one that brings back the plasmon resonance of gold.

**Spectra of hundreds of nanoparticles in minutes**<br>Internship at the ICMM-CSIC, January 2026. I moved the problem from TD-DFTB to the discrete dipole approximation (ADDA), with results close to the measured spectra.

<details>
<summary>More about both</summary>
<br>

**Thesis** (defence in June 2027), at UNED in collaboration with a group at the ICMM-CSIC whose experimental nanoparticles serve as the reference.

- A complete workflow from geometry to electronic structure to optical spectrum: SCC-DFTB and real-time TD-DFTB in DFTB+, with geometry generation and analysis in Python, validated with 34 convergence calculations.
- When my spectra disagreed with published ones, I repeated the calculation with the exact protocol of the parameter set's authors, in correspondence with them. It gave my spectrum again, not the published one; the origin of the difference is still open.
- Separately, I found a flaw in the published parameters for gold and built a first corrected set. With it the plasmon resonance of gold behaves much as it should; further refinement is planned.
- The simulations run for hours on three machines (Apple M4, Ryzen under WSL2 and a Xeon server), with OpenMP scaling and dense matrices of several GB. The code is not public yet.

**Internship.** TD-DFTB needed days per particle. With ADDA, the spectra of gold, silver and gold-silver particles of different sizes, shapes and orientations take minutes on a laptop, averaged and including substrate and medium.

</details>

## Mathematics

<table>
<tr>
<td width="33%" valign="top">
<a href="https://github.com/IgnacioBolivarCenteno/shortest-closed-geodesic-on-spheres"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/geodesic-dark.svg"><img src="assets/geodesic-light.svg" width="100%" alt="A closed geodesic around the waist of a sphere"></picture></a>
<br><b><a href="https://github.com/IgnacioBolivarCenteno/shortest-closed-geodesic-on-spheres">Shortest closed geodesic</a></b><br>
Every smooth sphere of area <i>A</i>, however deformed, has one with <i>L</i>² ≤ 7.26 <i>A</i>. Best public constant since 2006: 32. Conjectured: 3.46.
</td>
<td width="33%" valign="top">
<a href="https://github.com/IgnacioBolivarCenteno/spanning-forest-negative-correlation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/forest-dark.svg"><img src="assets/forest-light.svg" width="100%" alt="A random spanning forest of a planar graph"></picture></a>
<br><b><a href="https://github.com/IgnacioBolivarCenteno/spanning-forest-negative-correlation">Random spanning forests</a></b><br>
Are any two edges negatively correlated? Seven partial results on the Kahn-Grimmett-Winkler conjecture, which is still open.
</td>
<td width="33%" valign="top">
<a href="https://github.com/IgnacioBolivarCenteno/griffiths-inequality-vector-spins"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/spins-dark.svg"><img src="assets/spins-light.svg" width="100%" alt="Spins of a ferromagnet on a square lattice"></picture></a>
<br><b><a href="https://github.com/IgnacioBolivarCenteno/griffiths-inequality-vector-spins">Griffiths inequality for spins</a></b><br>
Can a stronger bond weaken a correlation? Special cases for O(<i>n</i>) magnets with <i>n</i> ≥ 3; open in general.
</td>
</tr>
</table>

| Smaller questions, answered | Asked by | Lean proof |
|:--|:--|:--|
| [Ratios of spanning forest counts](https://github.com/IgnacioBolivarCenteno/spanning-forest-ratios) | Bencs, Csikvári | complete |
| [Rooted forests on directed graphs](https://github.com/IgnacioBolivarCenteno/rooted-forests-on-digraphs) | Avena, Driessen, Koperberg | complete |
| [Negative dependence in permutations](https://github.com/IgnacioBolivarCenteno/permutation-negative-dependence) | Su, Zou, Hu | complete |
| [Acyclic subgraphs of cubic graphs](https://github.com/IgnacioBolivarCenteno/acyclic-subgraphs-of-cubic-graphs) | Borbényi, Csikvári, Luo | first part |
| [Matroids with positively correlated elements](https://github.com/IgnacioBolivarCenteno/half-plane-property-counterexamples) | Tewari | main examples |

<sub>No human expert has reviewed these proofs yet. Each repository says what is proved, what was known before, and what has been checked.</sub>

## Computation

- [**linear-code-records**](https://github.com/IgnacioBolivarCenteno/linear-code-records) · thirteen codes over GF(4) above the bounds of [codetables.de](https://www.codetables.de), submitted and waiting for its maintainer
- [**Table of constant-weight codes**](https://aeb.win.tue.nl/codes/Andw.html) · two new lower bounds, A(26,10,12) ≥ 213 and A(54,6,5) ≥ 2210, now in Brouwer's table
- [**LMFDB issue 7221**](https://github.com/LMFDB/lmfdb/issues/7221) · which classes of abelian threefolds over F₁₁ and F₁₃ contain a Jacobian; an independent check whose counts agree exactly with the database
- [**adda-formulation-benchmark**](https://github.com/IgnacioBolivarCenteno/adda-formulation-benchmark) · 1,003 light-scattering runs against exact Mie theory; the proposed new default is less accurate for optically soft spheres
- [**polymarket-arbitrage-research**](https://github.com/IgnacioBolivarCenteno/polymarket-arbitrage-research) · do related prediction markets offer arbitrage? Real, but too small to pay (paper trading only)
