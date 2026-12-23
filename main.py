
import numpy as np
from itertools import combinations
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(1)

# ---------- 1. Page curve ----------
def haar_gate():
    q, r = np.linalg.qr(rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4)))
    return q * (np.diag(r) / abs(np.diag(r)))

def scramble(n, depth):
    psi = np.zeros(2**n, complex); psi[0] = 1
    for d in range(depth):
        for i in range(d % 2, n-1, 2):              # brickwork layout
            t = psi.reshape(2**i, 4, -1)
            psi = np.einsum("ab,xbz->xaz", haar_gate(), t).reshape(-1)
    return psi

def entropy(psi, k):
    p = np.linalg.svd(psi.reshape(2**k, -1), compute_uv=False)**2
    p = p[p > 1e-14]
    return -np.sum(p * np.log(p))

# ---------- 2. SYK ----------
X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1]); I = np.eye(2)

def majoranas(nq):                                   # Jordan-Wigner, chi^2 = 1
    out = []
    for i in range(nq):
        for P in (X, Y):
            m = np.eye(1)
            for op in [Z]*i + [P] + [I]*(nq-i-1):
                m = np.kron(m, op)
            out.append(m)
    return out

def evolve(H, t):
    E, V = np.linalg.eigh(H)
    return (V * np.exp(-1j*E*t)) @ V.conj().T

if __name__ == "__main__":
    n = 10
    ks = np.arange(n+1)
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(15, 4.5))
    for depth in (2, 5, 40):
        psi = scramble(n, depth)
        a.plot(ks, [entropy(psi, k) for k in ks], "o-", label=f"Depth {depth}")
    m = np.minimum(ks, n-ks)
    a.plot(ks, m*np.log(2) - 2.0**(2*m-n-1), "k--", label="Page formula (approx.)")
    a.set(xlabel="Radiated qubits", ylabel="Entanglement entropy", title="Page curve")

    N = 12                                            # Majoranas -> 6 qubits
    chi = majoranas(N//2)
    dim = 2**(N//2)
    terms = []
    for i, j, k, l in combinations(range(N), 4):
        J = rng.normal(0, np.sqrt(6/N**3))
        terms.append((J/4, chi[i] @ chi[j] @ chi[k] @ chi[l]))   # chi/sqrt(2) convention
    H = sum(g*P for g, P in terms)

    T, steps = 5.0, [5, 10, 20, 40, 80]
    exact = evolve(H, T)[:, 0]
    err = []
    for s in steps:
        U = np.eye(dim)
        for g, P in terms:                            # P^2 = 1: one Pauli rotation each
            U = (np.cos(g*T/s)*np.eye(dim) - 1j*np.sin(g*T/s)*P) @ U
        psi = np.linalg.matrix_power(U, s)[:, 0]
        err.append(1 - abs(np.vdot(exact, psi))**2)
    b.loglog(steps, err, "o-")
    b.set(xlabel="Trotter steps", ylabel="Infidelity", title="SYK simulation error (t=5)")

    times = np.linspace(0, 30, 120)
    F = []
    for t in times:
        U = evolve(H, t)
        W = U.conj().T @ chi[0] @ U
        F.append(-np.trace(W @ chi[1] @ W @ chi[1]).real / dim)
    c.plot(times, F)
    c.set(xlabel="Time (1/J)", ylabel="OTOC (normalised)", title="Information scrambling")

    a.legend()
    for ax in (a, b, c):
        ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("quantum_blackhole_results.png", dpi=140)
    psi = scramble(n, 40)
    print(f"Half-system entropy {entropy(psi, 5):.3f} (Page approx. {5*np.log(2)-0.5:.3f})")
    print("Trotter infidelity:", [f"{e:.1e}" for e in err])
    print(f"OTOC start {F[0]:.2f}, late-time mean {np.mean(F[-30:]):.2f}; terms={len(terms)}")
