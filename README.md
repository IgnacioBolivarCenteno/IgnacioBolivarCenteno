# Ignacio Bolívar Centeno

Physicist with a computational background (final-year physics degree at UNED, Madrid). My work is
computational research in physics and mathematics: simulations of metal nanoparticles (DFTB+,
LAMMPS, ADDA, scientific Python) and open problems where a result can be checked exactly, by
independent recomputation or by a machine-checked proof. The published results and the software
below were done with heavy use of AI agents that I direct; the last section says how for each
project.

## Research results

- **A bound towards the Kahn-Grimmett-Winkler conjecture.** In a random spanning forest of any
  finite weighted graph, any two edges e and f satisfy P(e, f) ≤ (76/75) P(e) P(f). The conjecture
  says the factor can be 1 and is open; the best factor before was about 1.0188. The proof is
  checked in Lean 4 with only the standard axioms. Statement, proof, certificate and programs are in
  [spanning-forest-negative-correlation](https://github.com/IgnacioBolivarCenteno/spanning-forest-negative-correlation),
  archived on Zenodo as [10.5281/zenodo.25341014](https://doi.org/10.5281/zenodo.25341014)
  (2026-12-17). Not yet reviewed by anyone outside.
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
  [LMFDB issue 7221](https://github.com/LMFDB/lmfdb/issues/7221) I computed which of the 22,046
  isogeny classes with unknown status contain a Jacobian, and the number of Jacobians in all 80,914
  classes. The LMFDB team had computed the same data on its own;
  [Andrew Sutherland confirmed](https://github.com/LMFDB/lmfdb/issues/7221#issuecomment-6733124750)
  that the counts agree exactly, so the database uses theirs and mine served as an independent check.
- **Which formulation should be the default in ADDA?** A benchmark of the formulations of the
  light-scattering code ADDA (LDR, FCD, IGT_SO and IGT) for spheres against exact Mie theory:
  1,003 runs at 32 combinations of size and refractive index. On the default grid, the formulation
  proposed as the new default (IGT_SO) underestimates extinction by about 2.9% for optically soft
  spheres, where the current default (LDR) is within a few hundredths of a percent, and it is less
  accurate at 23 of the 32 points for about the same cost. Report, tables, figures and scripts are in
  [adda-formulation-benchmark](https://github.com/IgnacioBolivarCenteno/adda-formulation-benchmark).
  Not yet reviewed by the ADDA maintainers.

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

## Software

- **APAB: do logically related prediction markets offer arbitrage?** A Python system (with a Rust
  core for the live market feed) that finds logical relationships between Polymarket markets, such
  as "this outcome implies that one", and then uses an integer-programming solver to check live
  order books for baskets that pay out in every possible outcome. The relationships are proposed
  by language models that read the full resolution rules of each market; deterministic code and
  independent verifier models then try to break every proposal, and nothing is used before it
  passes. A benchmark measures how many real relationships the pipeline finds. It ran in paper
  trading only: simulated trades on live public data. After five and a half days of recording I
  stopped the project on its own measurements: the opportunities are real but too small and too
  short-lived to pay a small operator. Code, benchmarks and results:
  [polymarket-arbitrage-research](https://github.com/IgnacioBolivarCenteno/polymarket-arbitrage-research).

## How AI was used

For the mathematics and the ADDA benchmark I run teams of AI agents (Claude, and OpenAI's GPT-6.3
Astra for the hardest mathematics). I choose the problem, set up the attack, and require
independent checks before anything counts: separate agents that recompute each result, exact
arithmetic, searches for earlier work and, where it fits, a machine-checked proof in Lean.

- Spanning-forest bound: the key step was found by GPT-6.3 Astra working from notes prepared with
  Claude; Claude agents checked the argument, wrote the Lean proof and drafted the text.
- Codes, LMFDB data and ADDA benchmark: Claude agents wrote and ran the searches and the checks
  under my direction, and separate agents rebuilt and rechecked every result before it was sent.
- APAB: the code and many design decisions were made by Claude under my supervision.

I chose the problems, directed the work and approved what was published.
