# Quantum Computing Approaches to Black Hole Physics and Astrophysical Systems

<p align="center">
<strong>Quantum Computing | Black Hole Information | Quantum Many-Body Physics | Quantum Chaos | Theoretical and Computational Physics</strong>
</p>

<p align="center">
<img src="quantum_blackhole_results.png" alt="Page curve, SYK Trotter simulation infidelity, and quantum information scrambling" width="100%">
</p>

## Overview

The intersection of quantum information theory, black hole physics, and quantum many-body dynamics provides a powerful theoretical framework for investigating some of the fundamental questions in modern physics.

One of the central questions is how quantum information behaves in systems involving strong interactions, chaotic evolution, and black-hole-inspired dynamics.

The black hole information paradox, Page curve, quantum entanglement, and information scrambling are closely connected to the broader study of quantum information and holographic theories.

This project develops a computational framework to investigate three related aspects of quantum many-body physics:

1. **Page Curve and Entanglement Entropy:** Simulates random quantum circuits using Haar-random two-qubit unitary gates and investigates subsystem entanglement entropy as qubits are progressively partitioned.
2. **Sachdev–Ye–Kitaev Model:** Constructs a finite-dimensional SYK Hamiltonian and compares exact quantum evolution against first-order Trotterized evolution.
3. **Quantum Information Scrambling:** Calculates an out-of-time-order correlator (OTOC) to investigate the spreading of quantum operators and the decay of initially localized information.

The implementation combines random unitary quantum circuits, matrix-based quantum dynamics, numerical diagonalization, and quantum information diagnostics.

## Research Objectives

- Investigate entanglement growth in random quantum circuits.
- Reconstruct numerical Page-curve-like behaviour.
- Compare simulated entanglement entropy with an approximate Page formula.
- Construct a finite-size Sachdev–Ye–Kitaev Hamiltonian.
- Represent Majorana fermionic operators using Jordan–Wigner transformations.
- Investigate exact quantum time evolution.
- Evaluate first-order Trotter decomposition accuracy.
- Quantify quantum-state infidelity across different Trotter step counts.
- Calculate out-of-time-order correlators.
- Investigate quantum information scrambling in an interacting many-body system.
- Explore computational connections between quantum information theory, quantum chaos, and black-hole-inspired theoretical models.

# 1. Random Quantum Circuits and the Page Curve

## 1.1 Quantum Circuit Construction

The first component investigates entanglement growth through random quantum circuits.

The simulation begins with an initial product state:

\[
|\psi_0\rangle=|0\rangle^{\otimes n}
\]

The system contains:

\[
n=10
\]

qubits.

Random two-qubit unitary operations are applied using a brickwork circuit architecture.

Each two-qubit gate is generated from a complex random matrix using QR decomposition.

The resulting unitary matrices approximate Haar-random two-qubit operations.

The circuit alternates between neighbouring qubit pairs across successive layers.

This produces a progressively entangled many-body quantum state.

## 1.2 Haar-Random Unitary Gates

A Haar-random unitary matrix is sampled from the invariant probability distribution over the unitary group.

The implementation generates a complex Gaussian random matrix:

\[
A=X+iY
\]

where \(X\) and \(Y\) contain independent normally distributed random entries.

QR decomposition is performed:

\[
A=QR
\]

The phase of the diagonal entries of \(R\) is used to correct the resulting unitary matrix.

This produces random two-qubit gates for the circuit simulation.

## 1.3 Entanglement Entropy

The quantum state is partitioned into two subsystems:

\[
A\cup B
\]

The coefficient matrix of the bipartite state is reshaped into:

\[
M\in\mathbb C^{2^k\times2^{n-k}}
\]

A singular value decomposition is performed:

\[
M=U\Sigma V^\dagger
\]

The eigenvalues of the reduced density matrix are obtained from:

\[
p_i=\sigma_i^2
\]

where \(\sigma_i\) are the singular values.

The subsystem von Neumann entropy is then calculated as:

\[
S_A=-\sum_i p_i\ln p_i
\]

This measures the entanglement between the selected subsystem and the remaining qubits.

The entropy is expressed in natural logarithmic units (nats).

## 1.4 Page Curve Approximation

The simulation investigates entanglement entropy for different subsystem sizes.

The approximate Page expression used in the implementation is:

\[
S_{\mathrm{Page}}
\approx
m\ln 2-2^{2m-n-1}
\]

where:

\[
m=\min(k,n-k)
\]

The entropy is calculated for:

- Circuit depth 2.
- Circuit depth 5.
- Circuit depth 40.

These configurations investigate how circuit depth influences the development of entanglement.

### Scientific Interpretation

At shallow circuit depths, the quantum state may not be sufficiently scrambled to approach the expected Page-like entropy profile.

As circuit depth increases, the state becomes more entangled.

The deeper circuit approaches the approximate Page curve more closely.

This provides a controlled numerical illustration of entanglement growth in random quantum circuits.

**Physical interpretation:** This is a random-circuit model of Page-like entanglement behaviour. It does not directly simulate Hawking particle emission or the complete evaporation of a physical black hole.

# 2. Sachdev–Ye–Kitaev (SYK) Quantum Many-Body Model

## 2.1 Introduction

The Sachdev–Ye–Kitaev model is a strongly interacting quantum many-body system involving randomly coupled fermionic degrees of freedom.

It is widely studied in theoretical physics because of its connections to quantum chaos, strongly correlated matter, and holographic models of gravity.

The project constructs a finite-dimensional SYK Hamiltonian using Majorana operators.

The implementation uses:

\[
N=12
\]

Majorana operators, represented using:

\[
n_q=\frac{N}{2}=6
\]

qubits.

## 2.2 Majorana Fermion Operators

Majorana operators satisfy the anticommutation relations:

\[
\{\chi_i,\chi_j\}=2\delta_{ij}I
\]

The implementation constructs these operators using the Jordan–Wigner transformation.

The Pauli matrices are:

\[
X=
\begin{pmatrix}
0&1\\
1&0
\end{pmatrix}
\]

\[
Y=
\begin{pmatrix}
0&-i\\
i&0
\end{pmatrix}
\]

\[
Z=
\begin{pmatrix}
1&0\\
0&-1
\end{pmatrix}
\]

The Majorana operators are represented as:

\[
\chi_{2j}
=
Z^{\otimes j}\otimes X
\otimes I^{\otimes(n_q-j-1)}
\]

\[
\chi_{2j+1}
=
Z^{\otimes j}\otimes Y
\otimes I^{\otimes(n_q-j-1)}
\]

This construction provides a matrix representation of the fermionic operators in a finite qubit Hilbert space.

## 2.3 SYK Hamiltonian

The quartic SYK Hamiltonian is constructed as:

\[
H=
\sum_{i<j<k<l}
\frac{J_{ijkl}}{4}
\chi_i\chi_j\chi_k\chi_l
\]

where the random couplings are sampled from a Gaussian distribution:

\[
J_{ijkl}\sim
\mathcal N\left(0,\frac{6}{N^3}\right)
\]

The simulation generates all distinct four-index combinations of the 12 Majorana operators.

The number of interaction terms is:

\[
\binom{12}{4}=495
\]

The Hamiltonian is assembled using the corresponding Majorana matrix products.

This produces a finite-dimensional interacting quantum system suitable for exact numerical evolution.

# 3. Exact Quantum Time Evolution

The exact time-evolution operator is:

\[
U(t)=e^{-iHt}
\]

The Hamiltonian is diagonalized:

\[
H=V\Lambda V^\dagger
\]

The evolution operator is calculated using:

\[
U(t)=
V e^{-i\Lambda t}V^\dagger
\]

The initial state is:

\[
|\psi(0)\rangle=|0\rangle^{\otimes6}
\]

The exact evolved state is:

\[
|\psi(t)\rangle=U(t)|\psi(0)\rangle
\]

This exact diagonalization approach provides a numerical reference for evaluating approximate quantum simulation methods.

# 4. Trotterized Quantum Evolution

## 4.1 First-Order Trotter Decomposition

The SYK Hamiltonian consists of multiple interaction terms:

\[
H=\sum_a H_a
\]

The exact evolution is approximated using a first-order product formula:

\[
e^{-iHt}
\approx
\left[
\prod_a e^{-iH_at/s}
\right]^s
\]

where \(s\) is the number of Trotter steps.

Each quartic interaction term is implemented as a matrix exponential.

The simulation uses:

\[
s\in\{5,10,20,40,80\}
\]

The approximate evolution is compared with exact diagonalization at:

\[
t=5
\]

## 4.2 State Infidelity

The accuracy of the Trotterized evolution is evaluated using state infidelity:

\[
\mathcal I=
1-
\left|
\langle\psi_{\mathrm{exact}}
|
\psi_{\mathrm{Trotter}}\rangle
\right|^2
\]

A smaller infidelity indicates closer agreement between the approximate and exact evolved states.

The simulation plots infidelity against the number of Trotter steps using logarithmic axes.

### Scientific Interpretation

Increasing the number of Trotter steps reduces the time increment used in each product-formula approximation.

The resulting evolution more closely approaches the exact Hamiltonian dynamics.

The numerical results provide a comparison of approximation accuracy and computational requirements for finite-size quantum many-body simulation.

# 5. Quantum Information Scrambling

## 5.1 Operator Spreading

Quantum information scrambling describes the process through which initially localized quantum information becomes distributed across many degrees of freedom in an interacting system.

This behaviour is investigated using an out-of-time-order correlator.

The simulation evolves a Majorana operator:

\[
W(t)=U^\dagger(t)\chi_0U(t)
\]

A second Majorana operator, \(\chi_1\), is used to construct the OTOC.

## 5.2 Out-of-Time-Order Correlator

The normalized OTOC is calculated as:

\[
F(t)=
-\frac{1}{D}
\mathrm{Tr}
\left[
W(t)\chi_1W(t)\chi_1
\right]
\]

where:

\[
D=2^{n_q}=64
\]

is the Hilbert-space dimension.

The simulation evaluates the OTOC over:

\[
0\leq t\leq30
\]

in units of inverse coupling strength.

## 5.3 Interpretation

At the initial time, the selected operators have a well-defined relationship.

As the interacting system evolves, the initially localized operator becomes increasingly complex.

The OTOC provides a diagnostic of the resulting operator spreading and information scrambling.

The decay and subsequent finite-size fluctuations of the correlator illustrate the dynamics of quantum information in the finite-dimensional SYK system.

**Physical interpretation:** The OTOC is a diagnostic of operator growth and quantum scrambling. Its behaviour in this finite-size model is not, by itself, proof of black-hole formation or a quantitative measurement of astrophysical black-hole dynamics.

# 6. Computational Results and Visualization

The implementation generates a three-panel scientific visualization.

### 6.1 Page Curve

The first panel displays entanglement entropy against the number of radiated or partitioned qubits.

Three circuit depths are compared:

- Depth 2.
- Depth 5.
- Depth 40.

The approximate Page formula is displayed as a dashed reference curve.

The deeper random circuit produces an entropy profile closer to the approximate Page prediction.

### 6.2 SYK Simulation Error

The second panel displays the Trotter simulation infidelity at:

\[
t=5
\]

The horizontal axis represents the number of Trotter steps.

The numerical results show decreasing infidelity as the number of steps increases.

### 6.3 Information Scrambling

The third panel displays the normalized OTOC as a function of time.

The decay from its initial value illustrates the development of operator spreading and quantum information scrambling.

The late-time behaviour includes finite-size fluctuations.

### Overall Scientific Significance

These three computational experiments connect:

- Entanglement growth.
- Random quantum circuits.
- Quantum many-body dynamics.
- Hamiltonian simulation.
- Numerical approximation errors.
- Quantum chaos.
- Information scrambling.

Together, they provide a compact computational investigation of theoretical concepts relevant to quantum information and black-hole-inspired many-body physics.

# 7. Computational Workflow

1. Initialize a reproducible random number generator.
2. Generate Haar-random two-qubit unitary gates.
3. Construct brickwork random quantum circuits.
4. Calculate subsystem entanglement entropy using singular value decomposition.
5. Compare numerical entropy with the approximate Page expression.
6. Construct Jordan–Wigner Majorana operators.
7. Generate random quartic SYK interaction couplings.
8. Assemble the finite-dimensional SYK Hamiltonian.
9. Diagonalize the Hamiltonian for exact time evolution.
10. Implement first-order Trotterized evolution.
11. Calculate state infidelity for different Trotter step counts.
12. Construct the time-evolved operator for OTOC calculations.
13. Evaluate the normalized OTOC across the selected time interval.
14. Generate and save the combined scientific visualization.

# 8. Technology Stack

| Technology | Application |
|---|---|
| Python | Computational implementation |
| NumPy | Matrix operations and numerical calculations |
| NumPy linear algebra | QR decomposition, SVD, eigendecomposition |
| Matplotlib | Scientific visualization |
| Jordan–Wigner transformation | Fermionic-to-qubit operator representation |

The project uses direct matrix-based simulation rather than a hardware quantum processor or a dedicated quantum-circuit simulator.

# 9. Installation and Execution

## Requirements

```bash
pip install numpy matplotlib
```

## Run the simulation

```bash
python main.py
```

## Generated output

```text
quantum_blackhole_results.png
```

The program also prints:

- Half-system entanglement entropy.
- Approximate Page entropy for comparison.
- Trotter simulation infidelities.
- Initial and late-time OTOC statistics.
- Number of quartic SYK interaction terms.

# 10. Project Structure

```text
Quantum-Computing-Approaches-to-Black-Hole-Physics-and-Astrophysical-Systems/
│
├── main.py
├── quantum_blackhole_results.png
└── README.md
```

# 11. Model Assumptions and Limitations

- The random-circuit simulation uses a finite system of ten qubits.
- Haar-random two-qubit gates are applied in a brickwork architecture.
- The Page curve is an approximate reference for random-state entanglement, not a complete black-hole evaporation model.
- The SYK model uses twelve Majorana operators represented by six qubits.
- The random interaction couplings are generated from a specified Gaussian distribution.
- The simulation uses exact diagonalization, which becomes computationally expensive as the Hilbert-space dimension increases.
- The Trotter analysis uses a first-order product formula.
- The OTOC is calculated for a finite-dimensional system and exhibits finite-size effects.
- No gravitational spacetime geometry is explicitly evolved.
- No Hawking radiation field or physical black-hole evaporation process is directly simulated.
- No experimental quantum processor is used.

These limitations define the scope of the computational investigation and distinguish theoretical model simulations from physical black-hole observations.

# 12. Future Research Directions

## Quantum Information and Black Hole Physics

- Investigate more detailed Page-curve models.
- Explore quantum circuit models of information recovery.
- Study entanglement entropy in larger random quantum systems.
- Investigate quantum teleportation and information recovery models.
- Explore holographic quantum error correction.

## Quantum Many-Body Physics

- Extend the SYK model to larger Majorana systems.
- Investigate different SYK coupling ensembles.
- Compare different Hamiltonian simulation methods.
- Implement higher-order Trotter-Suzuki decompositions.
- Study finite-size scaling of quantum scrambling.
- Investigate spectral statistics and quantum chaos diagnostics.

## Quantum Computing

- Develop gate-level quantum circuits for SYK interactions.
- Investigate circuit depth and gate complexity.
- Compare classical matrix evolution with quantum-circuit simulation.
- Explore variational quantum simulation.
- Investigate quantum error correction in many-body dynamics.

## Astrophysical and Theoretical Connections

- Investigate holographic descriptions of strongly interacting quantum systems.
- Explore theoretical connections between quantum entanglement and spacetime geometry.
- Study black-hole-inspired quantum information models.
- Investigate quantum chaos and gravitational holography.

# Research Significance

This project combines quantum information theory, theoretical physics, and computational quantum many-body methods to investigate entanglement growth, Hamiltonian evolution, and information scrambling.

The Page-curve-inspired random circuit analysis, finite-size SYK Hamiltonian, Trotter error evaluation, and OTOC calculations provide complementary computational approaches to studying quantum information dynamics.

The work establishes a foundation for further investigations into quantum chaos, holographic models, black-hole information theory, and quantum simulation.

## Author

**Srikanth Shanmugam**

Quantum Computing | Theoretical Physics | Quantum Information | Computational Astrophysics

- GitHub: https://github.com/srikth
- Portfolio: https://srikth.github.io

---

**Project status:** Completed computational implementation with random quantum circuit generation, entanglement entropy analysis, Page-curve comparison, finite-size SYK Hamiltonian construction, exact and Trotterized evolution, state-infidelity evaluation, and OTOC-based information scrambling analysis.

**Scientific qualification:** The results are numerical investigations of simplified quantum many-body models with theoretical connections to black-hole information physics. They are not direct simulations of astrophysical black holes or experimental demonstrations.
