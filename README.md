# Ignacio Bolívar Centeno

Physicist with a computational background, finishing a physics degree at UNED (Madrid). I work on
computational physics, mostly simulations of metal nanoparticles, and on open problems in
mathematics where a result can be checked exactly, by independent recomputation or by a
machine-checked proof.

## Physics

- **Degree thesis (in progress, defence in June 2027): optical, electronic and structural
  properties of gold and silver nanoparticles from DFTB simulations**, at UNED in collaboration
  with a group at the ICMM-CSIC whose experimental nanoparticles serve as the reference. I built
  a complete workflow from geometry to electronic structure to optical spectrum (SCC-DFTB and
  real-time TD-DFTB in DFTB+) for gold and silver clusters from tens of atoms to more than 2,000,
  with geometry generation and analysis in Python. The method is validated with a set of 34
  convergence calculations. When my spectra disagreed with published ones, I reproduced the
  exact protocol of the parameter set's authors, in correspondence with them, and showed that my
  calculation was correct. I then diagnosed the underlying flaw in the published parameter set
  and built a first corrected set: with it the plasmon resonance of gold appears in the
  simulated spectra and behaves much as it should. Further refinement is planned. The
  simulations run for hours on three machines (Apple M4, Ryzen under WSL2 and a Xeon server),
  with OpenMP scaling and dense matrices of several GB. The code is not public yet.
- **Research internship at the ICMM-CSIC (January 2026).** To predict the optical spectra of the
  gold, silver and gold-silver nanoparticles the group makes, I moved the problem from TD-DFTB,
  which needed days per particle, to the discrete dipole approximation (ADDA): spectra of
  hundreds of particles of different sizes, shapes and orientations in minutes on a laptop,
  averaged and including substrate and medium, close to the measured spectra.

## Research results

Each repository has the exact statements, the proofs or data, what has been checked and by whom, and how the
work was done.

### Mathematics

"Checked in Lean" means a complete Lean 4 proof with only the standard axioms. None of these proofs has
been reviewed by a human expert yet.

- **Towards the Kahn-Grimmett-Winkler conjecture.** The conjecture says that any two edges of a random
  spanning forest of a finite weighted graph are negatively correlated. It is open. Six partial results:
  the inequality with an extra factor 76/75 for every graph (I. O. Bado has since proved it with 81/80);
  the inequality itself for graphs in which some four vertices touch every edge, for two further
  families of edge pairs, and for large graphs in several dense and random classes; and an average
  version for every graph. Five are checked in Lean, the one on dense and random graphs in part.
  [spanning-forest-negative-correlation](https://github.com/IgnacioBolivarCenteno/spanning-forest-negative-correlation)
- **The shortest closed geodesic on a sphere.** On every smooth surface with the shape of a sphere, of area A,
  a shortest closed geodesic has length L with L² ≤ 7.26 A. The best earlier constant I know of is 32 (Rotman,
  2006); the conjectured one, 2√3 ≈ 3.46, remains open. A Lean proof covers the weaker constant 8 and assumes
  a list of known geometric facts.
  [shortest-closed-geodesic-on-spheres](https://github.com/IgnacioBolivarCenteno/shortest-closed-geodesic-on-spheres),
  [10.5281/zenodo.25702062](https://doi.org/10.5281/zenodo.25702062)
- **The second Griffiths inequality for O(n) spins.** In a ferromagnet whose spins are unit vectors in n dimensions,
  strengthening one bond should never weaken the correlation of two spins. This is known for n = 1 and 2 and
  open for n ≥ 3. Special cases for every n ≥ 3: four spins, graphs without a wheel minor, and some pairs on
  five spins; for n = 3 several of them are due to T. S. Tomar. The case of four spins is checked in Lean.
  [griffiths-inequality-vector-spins](https://github.com/IgnacioBolivarCenteno/griffiths-inequality-vector-spins),
  [10.5281/zenodo.25702976](https://doi.org/10.5281/zenodo.25702976)
- **Ratios of the numbers of spanning forests.** Three conjectures of Bencs and Csikvári are proved: among
  connected graphs with n vertices, the complete graph has the smallest ratio between the number of
  spanning forests with s components and with s - 1 components. Checked in Lean.
  [spanning-forest-ratios](https://github.com/IgnacioBolivarCenteno/spanning-forest-ratios),
  [10.5281/zenodo.25662820](https://doi.org/10.5281/zenodo.25662820)
- **Random rooted forests on directed graphs.** The probability that two vertices lie in different trees
  never decreases when the common root weight is increased, for every weighted digraph. This answers a question
  of Avena, Driessen and Koperberg. Checked in Lean.
  [rooted-forests-on-digraphs](https://github.com/IgnacioBolivarCenteno/rooted-forests-on-digraphs),
  [10.5281/zenodo.25667008](https://doi.org/10.5281/zenodo.25667008)
- **Negative dependence in random permutations.** A conjecture of Su, Zou and Hu is proved: if what is known
  about some cards of a random deal is changed to larger numbers, the other cards tend to be smaller.
  Checked in Lean.
  [permutation-negative-dependence](https://github.com/IgnacioBolivarCenteno/permutation-negative-dependence),
  [10.5281/zenodo.25663737](https://doi.org/10.5281/zenodo.25663737)
- **Acyclic subgraphs of cubic graphs.** The share of edge sets without a cycle is bounded away from 1 for all
  3-regular graphs, and tends to 0 as they grow. This answers a question of Borbényi, Csikvári and Luo.
  The first part is checked in Lean.
  [acyclic-subgraphs-of-cubic-graphs](https://github.com/IgnacioBolivarCenteno/acyclic-subgraphs-of-cubic-graphs),
  [10.5281/zenodo.25667317](https://doi.org/10.5281/zenodo.25667317)
- **Matroids with positively correlated elements.** Two questions of A. K. Tewari are answered in the negative:
  bicircular matroids need not be Rayleigh, so two elements can be positively correlated in a random basis, and
  positroids of rank three need not have the half-plane property. For rank three the criterion behind the first
  example was known (Sokal; Gao and Wagner). The two main examples are checked in Lean.
  [half-plane-property-counterexamples](https://github.com/IgnacioBolivarCenteno/half-plane-property-counterexamples),
  [10.5281/zenodo.25724334](https://doi.org/10.5281/zenodo.25724334)

### Codes and computations

- **New linear codes over GF(4).** Thirteen codes whose minimum distance is one or two above the
  lower bounds in Markus Grassl's tables at [codetables.de](https://www.codetables.de), as read
  on 2026-11-05; together they raise 29 cells of the table. They were sent to the table's
  maintainer on 2026-11-05 and are waiting in his queue. Generator matrices and constructions are in
  [linear-code-records](https://github.com/IgnacioBolivarCenteno/linear-code-records), archived
  on Zenodo as [10.5281/zenodo.23989998](https://doi.org/10.5281/zenodo.23989998).
- **New lower bounds for binary constant-weight codes.** A(26,10,12) ≥ 213, up from 208, from a code
  built by shortening Echols's (27,10,13) code and a local search; and A(54,6,5) ≥ 2210, up from
  2159, by shortening the code behind A(55,6,5) ≥ 2431. Both were added to Andries Brouwer's
  [table of bounds for constant-weight codes](https://aeb.win.tue.nl/codes/Andw.html) on
  2026-11-09.
- **Jacobians among abelian threefolds over F_11 and F_13.** For
  [LMFDB issue 7221](https://github.com/LMFDB/lmfdb/issues/7221): a computation of which of the
  22,046 isogeny classes with unknown status contain a Jacobian, and of the number of Jacobians in all
  80,914 classes. The LMFDB team had computed the same data on its own;
  [Andrew Sutherland confirmed](https://github.com/LMFDB/lmfdb/issues/7221#issuecomment-6733124750)
  that the counts agree exactly, so the database uses theirs and this one served as an independent check.
- **Which formulation should be the default in ADDA?** A benchmark of the formulations of the
  light-scattering code ADDA (LDR, FCD, IGT_SO and IGT) for spheres against exact Mie theory:
  1,003 runs at 32 combinations of size and refractive index. On the default grid, the formulation
  proposed as the new default (IGT_SO) underestimates extinction by about 2.9% for optically soft
  spheres, where the current default (LDR) is within a few hundredths of a percent, and it is less
  accurate at 23 of the 32 points for about the same cost. Report, tables, figures and scripts are in
  [adda-formulation-benchmark](https://github.com/IgnacioBolivarCenteno/adda-formulation-benchmark).
  Not yet reviewed by the ADDA maintainers.

## Software

- **APAB: do logically related prediction markets offer arbitrage?** A Python system (with a Rust
  core for the live market feed) that finds logical relationships between Polymarket markets, such
  as "this outcome implies that one", and uses an integer-programming solver to check live order
  books for baskets that pay out in every possible outcome. Language models read the resolution
  rules and propose the relationships; code and a separate verifier test each one before it is
  used. It ran in paper trading only: simulated trades on live public data. After five and a half
  days of recording I stopped the project on its own measurements: the opportunities are real but
  too small and too short-lived to pay a small operator. Code, benchmarks and results:
  [polymarket-arbitrage-research](https://github.com/IgnacioBolivarCenteno/polymarket-arbitrage-research).
